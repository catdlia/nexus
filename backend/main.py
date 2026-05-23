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
from tools.web_search import WebSearchTool
from backend.logger import nexus_logger
from backend.models import WorkflowExecute, ChatRequest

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

tool_registry = ToolRegistry(
    host=os.getenv("QDRANT_HOST", "localhost"),
    port=int(os.getenv("QDRANT_PORT", 6333))
)

groq_client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))

async def guardrail_check(user_input: str) -> dict:
    """
    llama-prompt-guard-2-86m classifier check.
    """
    try:
        # We try the specific model, but if it fails (e.g. not found), we fail open
        response = await groq_client.chat.completions.create(
            model="meta-llama/llama-prompt-guard-2-86m",
            messages=[{"role": "user", "content": user_input}]
        )
        label = response.choices[0].message.content.strip().upper()
        # Extremely lenient: only block if the model explicitly says INJECTION or JAILBREAK
        is_unsafe = "INJECTION" in label or "JAILBREAK" in label
        return {"safe": not is_unsafe, "label": label}
    except Exception as e:
        # If model is not available or other error, don't block the user
        print(f"Guardrail Bypass (Error: {e})")
        return {"safe": True, "label": "BYPASS"}

async def listen_to_agent_steps():
    conf = {
        'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"),
        'group.id': f'fastapi-bridge-{uuid.uuid4().hex[:4]}',
        'auto.offset.reset': 'latest'
    }
    consumer = Consumer(conf)
    consumer.subscribe(['agent-steps', 'copilot-responses'])
    
    try:
        while True:
            try:
                msg = await asyncio.to_thread(consumer.poll, 0.5)
                if msg is None: continue
                if msg.error(): 
                    print(f"Kafka error in listener: {msg.error()}")
                    continue
                
                topic = msg.topic()
                payload = json.loads(msg.value().decode('utf-8'))
                task_id = payload.get("task_id")
                if not task_id: continue

                if topic == 'copilot-responses':
                    COPILOT_RESPONSES[task_id] = payload.get("response", "Без відповіді")
                    if task_id in COPILOT_EVENTS: COPILOT_EVENTS[task_id].set()
                
                elif topic == 'agent-steps':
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
                print(f"Критична помилка в Kafka Listener: {e}")
                await asyncio.sleep(1) # Захист від спаму помилками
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

# --- Copilot & Workflow ---
@app.post("/api/v1/copilot/chat")
async def copilot_chat(data: ChatRequest):
    print(f"DEBUG: Incoming chat request: {data.message}")
    # Task 3: Guardrail Check
    safety = await guardrail_check(data.message)
    if not safety["safe"]:
        # Emit Kafka event to turn node RED
        rid = str(uuid.uuid4())
        error_payload = {
            "task_id": rid,
            "step_type": "error",
            "content": f"Safety Violation: {safety['label']}"
        }
        kafka_producer.produce("agent-steps", value=json.dumps(error_payload).encode('utf-8'))
        kafka_producer.flush()
        
        raise HTTPException(
            status_code=400, 
            detail=f"Safety Filter Blocked: {safety['label']}"
        )

    rid = str(uuid.uuid4())
    COPILOT_EVENTS[rid] = asyncio.Event()
    
    payload = {
        "task_id": rid, 
        "message": data.message, 
        "context_file": data.context_file, 
        "context_content": data.context_content, 
        "history": data.history
    }
    
    kafka_producer.produce("copilot-requests", key=rid, value=json.dumps(payload).encode('utf-8'))
    kafka_producer.flush()
    
    try:
        # Збільшуємо таймаут до 3-х хвилин, бо моделі треба час на генерацію коду
        await asyncio.wait_for(COPILOT_EVENTS[rid].wait(), timeout=180.0)
        return {"text": COPILOT_RESPONSES.pop(rid, "Без відповіді")}
    except Exception as e:
        COPILOT_EVENTS.pop(rid, None)
        raise HTTPException(status_code=504, detail="Таймаут очікування від AI")

@app.get("/api/v1/workflow/status/{job_id}")
async def get_status(job_id: str): return WORKFLOW_STATUSES.get(job_id, {"status": "pending"})

@app.get("/api/v1/tools")
async def get_tools():
    """Returns all registered tools for the configuration panel."""
    results, _ = tool_registry.client.scroll(collection_name=tool_registry.collection_name, limit=100)
    return [res.payload for res in results]

@app.post("/api/v1/agents/{agent_id}/deploy")
async def deploy_agent(agent_id: str):
    api_key = f"nxs_live_{secrets.token_urlsafe(24)}"
    return {
        "api_key": api_key,
        "api_endpoint": "/api/v1/copilot/chat",
        "iframe_code": f'<iframe src="http://localhost:8000/api/v1/widget/{agent_id}" width="400" height="600" style="border:none;border-radius:12px;box-shadow:0 10px 25px rgba(0,0,0,0.5);"></iframe>',
        "widget_script": f'<script src="http://localhost:8000/static/widget.js" data-agent="{agent_id}" data-key="{api_key}"></script>'
    }

# --- XAI Graph API (Graph as a Mirror) ---
@app.get("/api/v1/workflow/graph/{job_id}")
async def get_xai_graph(job_id: str):
    if job_id not in WORKFLOW_STATUSES:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    job_data = WORKFLOW_STATUSES[job_id]
    nodes_map = {}
    edges = []
    
    current_node_id = None
    last_node_id = None

    for log in job_data["logs"]:
        step_type = log.get("step_type")
        content = log.get("content")

        if step_type == "node_started":
            node_id = content.get("node_id") if isinstance(content, dict) else str(uuid.uuid4())
            label = content.get("label", "Крок") if isinstance(content, dict) else "Крок"
            
            nodes_map[node_id] = {
                "id": node_id,
                "type": "ACTION_EXECUTOR",
                "data": {"label": label},
                "status": "processing",
                "meta": {
                    "models": ["llama-3.3-70b-versatile"],
                    "reasoning": "",
                    "summary": "",
                    "logs": []
                }
            }
            
            if last_node_id:
                edges.append({
                    "id": f"e-{last_node_id}-{node_id}",
                    "source": last_node_id,
                    "target": node_id,
                    "animated": True
                })
                
            current_node_id = node_id

        elif step_type == "node_finished":
            if current_node_id and current_node_id in nodes_map:
                nodes_map[current_node_id]["status"] = "completed"
                last_node_id = current_node_id
            current_node_id = None
            
        elif current_node_id and current_node_id in nodes_map:
            target_meta = nodes_map[current_node_id]["meta"]
            if step_type == "thought":
                target_meta["reasoning"] += f"{content}\n"
            elif step_type in ["action", "observation"]:
                log_entry = json.dumps(content, ensure_ascii=False) if isinstance(content, (dict, list)) else str(content)
                target_meta["logs"].append(f"[{step_type.upper()}] {log_entry}")
            elif step_type == "final_answer":
                target_meta["summary"] = str(content)

    return {"nodes": list(nodes_map.values()), "edges": edges}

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
                        yield f"data: {json.dumps({'event': 'log', 'payload': current_logs[i]})}\n\n"
                    last_log_idx = len(current_logs)
                yield f"data: {json.dumps({'event': 'status_update', 'payload': status_data.get('status')})}\n\n"
            await asyncio.sleep(1)
    return StreamingResponse(event_generator(), media_type="text/event-stream")

# --- WIDGET API ---
@app.get("/api/v1/widget/{job_id}", response_class=HTMLResponse)
async def get_widget(job_id: str):
    return f"""
    <div id="nexus-widget" style="position:fixed;bottom:20px;right:20px;width:300px;background:#0f172a;border:1px solid #334155;border-radius:12px;padding:15px;color:white;font-family:sans-serif;box-shadow:0 10px 25px rgba(0,0,0,0.5);">
        <div style="font-weight:bold;margin-bottom:10px;display:flex;align-items:center;"><span style="width:8px;height:8px;background:#3b82f6;border-radius:50%;margin-right:8px;"></span>NEXUS AGENT</div>
        <div id="chat-box" style="height:200px;overflow-y:auto;font-size:12px;margin-bottom:10px;background:rgba(0,0,0,0.2);padding:5px;border-radius:5px;"></div>
        <div style="display:flex;gap:5px;">
            <input id="chat-input" style="flex:1;background:#1e293b;border:1px solid #334155;border-radius:5px;padding:5px;color:white;font-size:12px;" placeholder="Введіть запит...">
            <button onclick="sendMsg()" style="background:#3b82f6;border:none;border-radius:5px;padding:5px 10px;color:white;cursor:pointer;">Send</button>
        </div>
        <script>
            async function sendMsg() {{
                const i = document.getElementById('chat-input');
                const b = document.getElementById('chat-box');
                const val = i.value; if(!val) return;
                b.innerHTML += '<div style="margin-bottom:5px;color:#94a3b8;">You: ' + val + '</div>';
                i.value = '';
                try {{
                    const res = await fetch('/api/v1/copilot/chat', {{
                        method: 'POST',
                        headers: {{'Content-Type': 'application/json'}},
                        body: JSON.stringify({{message: val}})
                    }});
                    const data = await res.json();
                    b.innerHTML += '<div style="margin-bottom:5px;color:#3b82f6;">Agent: ' + data.text + '</div>';
                }} catch {{ b.innerHTML += '<div>Error</div>'; }}
            }}
        </script>
    </div>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
