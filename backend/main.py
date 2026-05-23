import os
import json
import logging
import sys
import uuid
import asyncio
import yaml
import secrets
from typing import List, Dict
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, status, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from confluent_kafka import Producer, Consumer
from groq import AsyncGroq
from dotenv import load_dotenv

load_dotenv()

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from vector_db.tool_registry import ToolRegistry
from vector_db.memory import QdrantMemory
from tools.web_search import WebSearchTool
from tools.file_system import FileSystemTool
from tools.python_executor import PythonExecutorTool
from tools.http_request import HttpTool
from backend.logger import nexus_logger
from backend.models import WorkflowExecute, ChatRequest

# Import Engines for Synchronous Backend
from engine.copilot import CopilotEngine
from engine.tool_generator import ToolGenerator
from engine.dag_orchestrator import DagOrchestrator
from engine.react_loop import AgentEngine

CONFIG_DIR = "./backend/configs"
WORKSPACE_DIR = "./backend/workspace"
STATIC_DIR = "./backend/static"

WORKFLOW_STATUSES = {} # job_id -> {status, active_nodes, logs}
COPILOT_EVENTS: Dict[str, asyncio.Event] = {}
COPILOT_RESPONSES: Dict[str, str] = {}

kafka_producer = Producer({'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")})

os.makedirs(CONFIG_DIR, exist_ok=True)
os.makedirs(WORKSPACE_DIR, exist_ok=True)
os.makedirs(STATIC_DIR, exist_ok=True)

# Initialize Tooling & Memory
qdrant_host = os.getenv("QDRANT_HOST", "localhost")
qdrant_port = int(os.getenv("QDRANT_PORT", 6333))

tool_registry = ToolRegistry(host=qdrant_host, port=qdrant_port)
memory = QdrantMemory(host=qdrant_host, port=qdrant_port)

api_key = os.getenv("GROQ_API_KEY")
groq_client = AsyncGroq(api_key=api_key)

# Setup Base Tools
tools_dict = {
    "web_search": WebSearchTool(),
    "file_system": FileSystemTool(),
    "python_executor": PythonExecutorTool(),
    "http_request": HttpTool()
}

# Initialize Engines directly in Backend for Synchronous Response
tool_gen = ToolGenerator(api_key=api_key, tool_registry=tool_registry)
copilot = CopilotEngine(api_key=api_key, tool_generator=tool_gen)
# Worker-like engine for async triggers from backend NOW HAS MEMORY AND TOOLS
agent_engine = AgentEngine(api_key=api_key, kafka_producer=kafka_producer, memory=memory, available_tools=tools_dict)
orchestrator = DagOrchestrator(agent_engine=agent_engine, tool_generator=tool_gen, tool_registry=tool_registry)

async def guardrail_check(user_input: str) -> dict:
    try:
        response = await groq_client.chat.completions.create(
            model="meta-llama/llama-prompt-guard-2-86m",
            messages=[{"role": "user", "content": user_input}]
        )
        label = response.choices[0].message.content.strip().upper()
        is_unsafe = "INJECTION" in label or "JAILBREAK" in label
        return {"safe": not is_unsafe, "label": label}
    except Exception as e:
        print(f"Guardrail Bypass (Error: {e})")
        return {"safe": True, "label": "BYPASS"}

async def listen_to_agent_steps():
    conf = {
        'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"),
        'group.id': f'fastapi-bridge-{uuid.uuid4().hex[:4]}',
        'auto.offset.reset': 'latest'
    }
    consumer = Consumer(conf)
    # We only listen to agent-steps now, copilot-responses is synchronous
    consumer.subscribe(['agent-steps'])
    
    try:
        while True:
            try:
                msg = await asyncio.to_thread(consumer.poll, 0.5)
                if msg is None: continue
                if msg.error(): continue
                
                payload = json.loads(msg.value().decode('utf-8'))
                task_id = payload.get("task_id")
                if not task_id: continue

                if task_id not in WORKFLOW_STATUSES:
                    WORKFLOW_STATUSES[task_id] = {"status": "processing", "active_nodes": [], "logs": [], "job_id": task_id}
                
                step_type = payload.get("step_type")
                content = payload.get("content")

                if step_type == "node_started":
                    n_id = content.get("node_id") if isinstance(content, dict) else None
                    if n_id and n_id not in WORKFLOW_STATUSES[task_id]["active_nodes"]:
                        WORKFLOW_STATUSES[task_id]["active_nodes"].append(n_id)
                elif step_type == "node_finished":
                    n_id = content.get("node_id") if isinstance(content, dict) else None
                    if n_id in WORKFLOW_STATUSES[task_id]["active_nodes"]:
                        WORKFLOW_STATUSES[task_id]["active_nodes"].remove(n_id)
                elif step_type == "workflow_completed":
                    WORKFLOW_STATUSES[task_id]["status"] = "completed"
                    WORKFLOW_STATUSES[task_id]["active_nodes"] = []
                elif step_type in ["error", "workflow_failed"]:
                    WORKFLOW_STATUSES[task_id]["status"] = "failed"
                
                WORKFLOW_STATUSES[task_id]["logs"].append(payload)
            except Exception as e:
                await asyncio.sleep(1)
    finally:
        consumer.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    asyncio.create_task(listen_to_agent_steps())
    yield

app = FastAPI(title="NEXUS IDE Orchestrator Backend", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# --- Workspace API ---
def get_safe_path(p):
    abs_w = os.path.abspath(WORKSPACE_DIR)
    abs_r = os.path.abspath(os.path.join(abs_w, p))
    if not abs_r.startswith(abs_w): raise HTTPException(status_code=403)
    return abs_r

@app.get("/api/v1/workspace/tree")
async def get_tree():
    def walk(p):
        return {"name": os.path.basename(p), "type": "dir", "children": [walk(os.path.join(p, c)) for c in os.listdir(p)]} if os.path.isdir(p) else {"name": os.path.basename(p), "type": "file"}
    return [walk(os.path.join(WORKSPACE_DIR, c)) for c in os.listdir(WORKSPACE_DIR)]

@app.get("/api/v1/workspace/file")
async def get_file(path: str):
    with open(get_safe_path(path), "r") as f: return {"content": f.read()}

@app.put("/api/v1/workspace/file")
async def update_file(p: dict):
    with open(get_safe_path(p['path']), "w") as f: f.write(p.get('content', ''))
    return {"status": "ok"}

# --- Synchronous Copilot Chat (FIX 1) ---
@app.post("/api/v1/copilot/chat")
async def copilot_chat(data: ChatRequest):
    safety = await guardrail_check(data.message)
    if not safety["safe"]:
        raise HTTPException(status_code=400, detail=f"Safety Filter Blocked: {safety['label']}")

    try:
        # Call copilot directly (Synchronous from Backend perspective)
        response = await copilot.chat(
            message=data.message,
            active_file=data.context_file or "",
            file_content=data.context_content or "",
            history=data.history or []
        )
        
        if "ACTION_TRIGGER_EXECUTION:" in response:
            parts = response.split("ACTION_TRIGGER_EXECUTION:")
            prefix_msg = parts[0].strip()
            task_desc = parts[1].strip()
            task_id = str(uuid.uuid4())
            
            # Start background worker via Kafka
            kafka_producer.produce('agent-tasks', value=json.dumps({
                "task_id": task_id, 
                "task_description": task_desc
            }).encode('utf-8'))
            kafka_producer.flush()

            # Include any previous messages (like "Tool generated successfully")
            base_text = f"{prefix_msg}\n\n" if prefix_msg else ""
            
            return {
                "text": f"{base_text}🚀 План затверджено! Починаю генерацію агента.\n\n**[Тестовий Віджет (Alpha)](http://localhost:8000/api/v1/widget/{task_id})**\n\n*Граф виконання будується на панелі зліва...*"
            }

        return {"text": response}
    except Exception as e:
        print(f"Copilot Chat Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/agent/{job_id}/chat")
async def agent_runtime_chat(job_id: str, data: ChatRequest):
    try:
        # Trigger the actual agent execution. This builds the graph and uses tools!
        result = await agent_engine.run(task_id=job_id, prompt=data.message)
        return {"text": result}
    except Exception as e:
        return {"text": f"Критична помилка агента: {str(e)}"}

# --- Compatibility Endpoint (FIX 4) ---
@app.post("/api/v1/orchestrator/run")
async def orchestrator_run(data: dict):
    """Mock endpoint to prevent UI crashes if still called."""
    return {
        "status": "ok",
        "message": "Compatibility mode active",
        "yaml_graph": "name: compatibility_mock\nnodes: []\nedges: []"
    }

@app.get("/api/v1/tools")
async def get_tools():
    results, _ = tool_registry.client.scroll(collection_name=tool_registry.collection_name, limit=100)
    return [res.payload for res in results]

@app.post("/api/v1/agents/{agent_id}/deploy")
async def deploy_agent(agent_id: str):
    api_key = f"nxs_live_{secrets.token_urlsafe(24)}"
    return {
        "api_key": api_key,
        "api_endpoint": "/api/v1/copilot/chat",
        "iframe_code": f'<iframe src="http://localhost:8000/api/v1/widget/{agent_id}" width="400" height="600"></iframe>',
        "widget_script": f'<script src="http://localhost:8000/static/widget.js" data-agent="{agent_id}"></script>'
    }

# --- SSE Streaming ---
@app.get("/api/v1/stream/{job_id}")
async def stream_job_events(job_id: str, request: Request):
    async def event_generator():
        last_log_idx = 0
        while True:
            if await request.is_disconnected(): break
            if job_id in WORKFLOW_STATUSES:
                status_data = WORKFLOW_STATUSES[job_id]
                current_logs = status_data.get("logs", [])
                if len(current_logs) > last_log_idx:
                    for i in range(last_log_idx, len(current_logs)):
                        log_item = current_logs[i]
                        # CRITICAL: Forward graph_update correctly to frontend
                        if log_item.get("step_type") == "graph_update":
                            yield f"data: {json.dumps({'event': 'graph_update', 'payload': log_item.get('content')})}\n\n"
                        else:
                            yield f"data: {json.dumps({'event': 'log', 'payload': log_item})}\n\n"
                    last_log_idx = len(current_logs)
                yield f"data: {json.dumps({'event': 'status_update', 'payload': status_data.get('status')})}\n\n"
            await asyncio.sleep(1)
    return StreamingResponse(event_generator(), media_type="text/event-stream")

# --- WIDGET API ---
@app.get("/api/v1/widget/{job_id}", response_class=HTMLResponse)
async def get_widget(job_id: str):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NEXUS Agent Workspace</title>
    <style>
        body {{ margin: 0; padding: 0; background-color: #0A0A0E; color: white; font-family: ui-sans-serif, system-ui, sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; }}
        .chat-container {{ width: 100%; max-width: 450px; height: 100vh; max-height: 700px; background: #0f172a; border: 1px solid #334155; border-radius: 12px; display: flex; flex-direction: column; overflow: hidden; box-shadow: 0 10px 25px rgba(0,0,0,0.5); }}
        .chat-header {{ font-weight: bold; padding: 15px 20px; background: #1e293b; border-bottom: 1px solid #334155; display: flex; align-items: center; font-size: 14px; letter-spacing: 1px; }}
        .status-dot {{ width: 8px; height: 8px; background: #3b82f6; border-radius: 50%; margin-right: 10px; box-shadow: 0 0 10px #3b82f6; animation: pulse 2s infinite; }}
        .chat-box {{ flex: 1; overflow-y: auto; padding: 20px; display: flex; flex-direction: column; gap: 12px; background: rgba(0,0,0,0.2); }}
        .input-area {{ display: flex; gap: 10px; padding: 15px; background: #1e293b; border-top: 1px solid #334155; }}
        .input-area input {{ flex: 1; background: #0A0A0E; border: 1px solid #334155; border-radius: 8px; padding: 12px; color: white; font-size: 14px; outline: none; transition: border-color 0.2s; }}
        .input-area input:focus {{ border-color: #3b82f6; }}
        .input-area button {{ background: #3b82f6; border: none; border-radius: 8px; padding: 0 20px; color: white; cursor: pointer; font-weight: bold; transition: background 0.2s; }}
        .input-area button:hover {{ background: #2563eb; }}
        .msg {{ padding: 12px 16px; border-radius: 12px; max-width: 85%; font-size: 14px; line-height: 1.5; word-wrap: break-word; }}
        .msg.user {{ background: rgba(255,255,255,0.05); color: #e2e8f0; align-self: flex-end; border-bottom-right-radius: 4px; }}
        .msg.agent {{ background: rgba(59,130,246,0.1); color: #93c5fd; align-self: flex-start; border-bottom-left-radius: 4px; border: 1px solid rgba(59,130,246,0.2); }}
        @keyframes pulse {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0.5; }} 100% {{ opacity: 1; }} }}
    </style>
</head>
<body>
    <div class="chat-container">
        <div class="chat-header"><span class="status-dot"></span>NEXUS DEPLOYED AGENT</div>
        <div id="chat-box" class="chat-box">
            <div class="msg agent">System Online. Agent <b>{job_id[:8]}</b> is ready for your requests.</div>
        </div>
        <div class="input-area">
            <input id="chat-input" placeholder="Введіть запит агенту..." onkeypress="if(event.key === 'Enter') sendMsg()">
            <button onclick="sendMsg()">Send</button>
        </div>
    </div>
    <script>
        async function sendMsg() {{
            const i = document.getElementById('chat-input');
            const b = document.getElementById('chat-box');
            const val = i.value.trim(); if(!val) return;
            
            b.innerHTML += `<div class="msg user">${{val}}</div>`;
            i.value = '';
            b.scrollTop = b.scrollHeight;
            
            try {{
                const res = await fetch('/api/v1/agent/{job_id}/chat', {{
                    method: 'POST',
                    headers: {{'Content-Type': 'application/json'}},
                    body: JSON.stringify({{message: val, history: []}})
                }});
                const data = await res.json();
                b.innerHTML += `<div class="msg agent">${{data.text || data}}</div>`;
            }} catch(e) {{
                b.innerHTML += `<div class="msg agent" style="color:#ef4444">Помилка з'єднання з бекендом</div>`;
            }}
            b.scrollTop = b.scrollHeight;
        }}
    </script>
</body>
</html>"""

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
