import os
import json
import logging
import sys
import uuid
import asyncio
from typing import List, Dict
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, status, Query
from fastapi.middleware.cors import CORSMiddleware
from confluent_kafka import Producer, Consumer, KafkaException

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import registry, tools and logger
from vector_db.tool_registry import ToolRegistry
from tools.web_search import WebSearchTool
from backend.logger import nexus_logger
from backend.models import WorkflowExecute, ChatRequest

CONFIG_DIR = "./backend/configs"
WORKSPACE_DIR = "./backend/workspace"

# Глобальний стан для хакатону (замінює базу даних для швидкості)
WORKFLOW_STATUSES = {}
COPILOT_EVENTS: Dict[str, asyncio.Event] = {}
COPILOT_RESPONSES: Dict[str, str] = {}

# Kafka producer configuration
kafka_producer = Producer({'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")})

# Create directories if they don't exist
os.makedirs(CONFIG_DIR, exist_ok=True)
os.makedirs(WORKSPACE_DIR, exist_ok=True)

# Initialize the ToolRegistry instance
tool_registry = ToolRegistry(
    host=os.getenv("QDRANT_HOST", "localhost"),
    port=int(os.getenv("QDRANT_PORT", 6333))
)

# Фоновий процес для прослуховування кроків від воркерів
async def listen_to_agent_steps():
    conf = {
        'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"),
        'group.id': f'fastapi-bridge-{uuid.uuid4().hex[:4]}',
        'auto.offset.reset': 'latest'
    }
    consumer = Consumer(conf)
    consumer.subscribe(['agent-steps', 'copilot-responses'])
    
    print("📡 FastAPI Consumer слухає топіки 'agent-steps' та 'copilot-responses'...")
    try:
        while True:
            # Poll Kafka in a separate thread to not block the event loop
            msg = await asyncio.to_thread(consumer.poll, 0.5)
            if msg is None:
                continue
            if msg.error():
                print(f"Kafka error: {msg.error()}")
                continue
            
            topic = msg.topic()
            try:
                payload = json.loads(msg.value().decode('utf-8'))
                task_id = payload.get("task_id")
                
                if not task_id:
                    continue

                # 1. Обробка відповідей Copilot
                if topic == 'copilot-responses':
                    response_text = payload.get("response", "Без відповіді")
                    COPILOT_RESPONSES[task_id] = response_text
                    if task_id in COPILOT_EVENTS:
                        COPILOT_EVENTS[task_id].set()
                
                # 2. Обробка кроків виконання графа
                elif topic == 'agent-steps':
                    if task_id not in WORKFLOW_STATUSES:
                        WORKFLOW_STATUSES[task_id] = {
                            "status": "processing", 
                            "active_nodes": [], 
                            "logs": [],
                            "job_id": task_id
                        }
                    
                    step_type = payload.get("step_type")
                    content = payload.get("content")

                    # Оновлення активних нод для Live Tracking
                    if step_type == "node_started":
                        node_id = content.get("node_id") if isinstance(content, dict) else None
                        if node_id and node_id not in WORKFLOW_STATUSES[task_id]["active_nodes"]:
                            WORKFLOW_STATUSES[task_id]["active_nodes"].append(node_id)
                    
                    elif step_type == "node_finished":
                        node_id = content.get("node_id") if isinstance(content, dict) else None
                        if node_id in WORKFLOW_STATUSES[task_id]["active_nodes"]:
                            WORKFLOW_STATUSES[task_id]["active_nodes"].remove(node_id)
                    
                    # Оновлення загального статусу
                    elif step_type == "workflow_completed":
                        WORKFLOW_STATUSES[task_id]["status"] = "completed"
                        WORKFLOW_STATUSES[task_id]["active_nodes"] = []
                    
                    elif step_type in ["error", "workflow_failed"]:
                        WORKFLOW_STATUSES[task_id]["status"] = "failed"
                    
                    WORKFLOW_STATUSES[task_id]["logs"].append(payload)

            except Exception as e:
                print(f"Error processing Kafka message: {e}")
    except Exception as e:
        print(f"Помилка Kafka Consumer у FastAPI: {e}")
    finally:
        consumer.close()

# Use lifespan to perform logic during application startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Запускаємо фоновий процес
    asyncio.create_task(listen_to_agent_steps())
    yield

app = FastAPI(title="NEXUS IDE Orchestrator Backend", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# Tool Discovery Endpoints
# ==========================================

@app.get("/api/v1/tools/search")
async def search_tools(q: str):
    nexus_logger.log_event("API", "Tool search requested", {"query": q})
    try:
        matched_tools = tool_registry.find_tools_for_task(q)
        return matched_tools
    except Exception as e:
        nexus_logger.log_error("Tool Search Error", e, {"query": q})
        raise HTTPException(status_code=500, detail=str(e))

# ==========================================
# Workspace & File API
# ==========================================

def get_safe_path(path: str) -> str:
    if not path:
        raise HTTPException(status_code=400, detail="Path is required")
    abs_workspace = os.path.abspath(WORKSPACE_DIR)
    requested_path = os.path.join(abs_workspace, path)
    abs_requested = os.path.abspath(requested_path)
    if not abs_requested.startswith(abs_workspace):
        raise HTTPException(status_code=403, detail="Access denied")
    return abs_requested

def get_workspace_node(path: str) -> dict:
    name = os.path.basename(path)
    if os.path.isdir(path):
        return {
            "name": name,
            "type": "dir",
            "children": [get_workspace_node(os.path.join(path, c)) for c in os.listdir(path)]
        }
    else:
        return {"name": name, "type": "file"}

@app.get("/api/v1/workspace/tree")
async def get_workspace_tree():
    if not os.path.exists(WORKSPACE_DIR): return []
    return [get_workspace_node(os.path.join(WORKSPACE_DIR, c)) for c in os.listdir(WORKSPACE_DIR)]

@app.get("/api/v1/workspace/file")
async def get_file(path: str = Query(...)):
    full_path = get_safe_path(path)
    if not os.path.exists(full_path) or os.path.isdir(full_path):
        raise HTTPException(status_code=404, detail="File not found")
    with open(full_path, "r", encoding="utf-8") as f:
        return {"content": f.read()}

@app.put("/api/v1/workspace/file")
async def update_file(payload: dict):
    path = payload.get("path")
    full_path = get_safe_path(path)
    try:
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(payload.get("content", ""))
        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/workspace/file")
async def create_file(payload: dict):
    path = payload.get("path")
    full_path = get_safe_path(path)
    try:
        if payload.get("is_folder"):
            os.makedirs(full_path, exist_ok=True)
        else:
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            with open(full_path, "w") as f: pass
        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/v1/workspace/file")
async def delete_file(path: str = Query(...)):
    full_path = get_safe_path(path)
    try:
        if os.path.isdir(full_path):
            import shutil
            shutil.rmtree(full_path)
        else:
            os.remove(full_path)
        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ==========================================
# Copilot & Workflow API
# ==========================================

@app.post("/api/v1/copilot/chat")
async def copilot_chat(data: ChatRequest):
    request_id = str(uuid.uuid4())
    payload = {
        "task_id": request_id, 
        "message": data.message, 
        "context_file": data.context_file, 
        "context_content": data.context_content,
        "history": [] # Можна додати історію з фронтенда
    }
    
    event = asyncio.Event()
    COPILOT_EVENTS[request_id] = event
    
    try:
        kafka_producer.produce("copilot-requests", key=request_id, value=json.dumps(payload).encode('utf-8'))
        kafka_producer.flush()
        
        # Чекаємо відповідь від воркера (максимум 60 секунд)
        await asyncio.wait_for(event.wait(), timeout=60.0)
        response_text = COPILOT_RESPONSES.pop(request_id, "Помилка: немає відповіді")
        COPILOT_EVENTS.pop(request_id, None)
        
        return {"text": response_text}
    except asyncio.TimeoutError:
        COPILOT_EVENTS.pop(request_id, None)
        COPILOT_RESPONSES.pop(request_id, None)
        raise HTTPException(status_code=504, detail="Таймаут очікування відповіді від Copilot")
    except Exception as e:
        COPILOT_EVENTS.pop(request_id, None)
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/workflow/execute")
async def execute_workflow(data: WorkflowExecute):
    job_id = f"job-{uuid.uuid4().hex[:8]}"
    safe_path = get_safe_path(data.config_path)
    
    try:
        with open(safe_path, "r", encoding="utf-8") as f:
            yaml_content = f.read()
            
        payload = {"task_id": job_id, "yaml_content": yaml_content}
        kafka_producer.produce("workflow-execute-requests", key=job_id, value=json.dumps(payload).encode('utf-8'))
        kafka_producer.flush()
        
        WORKFLOW_STATUSES[job_id] = {"status": "processing", "active_nodes": [], "logs": [], "job_id": job_id}
        return {"job_id": job_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/workflow/status/{job_id}")
async def get_workflow_status(job_id: str):
    return WORKFLOW_STATUSES.get(job_id, {"status": "pending", "active_nodes": [], "job_id": job_id})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
