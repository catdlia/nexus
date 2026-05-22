import os
import shutil
import sys
import json
from typing import List, Optional
from fastapi import FastAPI, HTTPException, status, Query, Request
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import time
import asyncio

# Add parent directory to sys.path for internal imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.kafka_producer import emit_event
from backend.logger import nexus_logger
from engine.orchestrator import NexusOrchestrator
from tools.web_search import WebSearchTool
from confluent_kafka import Producer, Consumer

app = FastAPI(title="NEXUS IDE Orchestrator Backend")

# Setup Kafka Producer for Orchestrator
kafka_conf = {
    'bootstrap.servers': os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092'),
    'client.id': 'nexus-backend-orchestrator'
}
try:
    producer = Producer(kafka_conf)
except Exception as e:
    print(f"Failed to init Kafka: {e}")
    producer = None

# Initialize Tools and Orchestrator
tools = [WebSearchTool()]
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key or groq_api_key == "mock_key":
    print("⚠️ WARNING: GROQ_API_KEY is not set or using mock_key. Orchestration will fail.")

orchestrator = NexusOrchestrator(
    api_key=groq_api_key or "mock_key",
    tools=tools,
    kafka_producer=producer
)

@app.get("/api/v1/health")
async def health_check():
    """Diagnostic endpoint to check system health"""
    kafka_status = "Connected" if producer is not None else "Disconnected"
    return {
        "status": "ok",
        "kafka": kafka_status,
        "groq_key_set": bool(groq_api_key and groq_api_key != "mock_key"),
        "workspace": WORKSPACE_DIR,
        "python_version": sys.version
    }

@app.get("/api/v1/workflow/stream/{job_id}")
async def stream_workflow_events(job_id: str):
    """
    Server-Sent Events endpoint to stream Kafka events for a specific job_id.
    """
    async def event_generator():
        print(f"📡 SSE: Attempting to start stream for {job_id}")
        conf = {
            'bootstrap.servers': os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092'),
            'group.id': f'nexus-stream-{job_id}-{int(time.time())}',
            'auto.offset.reset': 'earliest'
        }
        try:
            consumer = Consumer(conf)
            consumer.subscribe(['nexus_events'])
            print(f"✅ SSE: Connected to Kafka for {job_id}")
            
            while True:
                msg = await asyncio.to_thread(consumer.poll, 1.0)
                
                if msg is None:
                    yield ": heartbeat\n\n"
                    continue
                if msg.error():
                    print(f"⚠️ SSE: Kafka poll error: {msg.error()}")
                    continue
                
                try:
                    event_data = json.loads(msg.value().decode('utf-8'))
                    if event_data.get('job_id') == job_id or job_id == "all":
                        yield f"data: {json.dumps(event_data)}\n\n"
                        
                    if event_data.get('type') == 'WORKFLOW_COMPLETED' and event_data.get('job_id') == job_id:
                        print(f"🏁 SSE: Workflow {job_id} completed, closing stream")
                        break
                except Exception as e:
                    print(f"❌ SSE: Parse error: {e}")
                    continue
        except Exception as e:
            print(f"❌ SSE: Fatal error in stream: {e}")
            yield f"data: {json.dumps({'type': 'ERROR', 'content': str(e)})}\n\n"
        finally:
            if 'consumer' in locals():
                consumer.close()
            print(f"🔌 SSE: Stream closed for {job_id}")
            
    return StreamingResponse(event_generator(), media_type="text/event-stream")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware for request logging
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    try:
        response = await call_next(request)
        duration = time.time() - start_time
        
        nexus_logger.log_api_event(
            method=request.method,
            endpoint=str(request.url.path),
            status_code=response.status_code,
            details={"duration_ms": round(duration * 1000, 2)}
        )
        return response
    except Exception as e:
        nexus_logger.log_error("API_MIDDLEWARE", e)
        return HTTPException(status_code=500, detail=str(e))

WORKSPACE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "workspace")
os.makedirs(WORKSPACE_DIR, exist_ok=True)

# --- Models ---

class FileUpdate(BaseModel):
    path: str
    content: str

class FileCreate(BaseModel):
    path: str
    is_folder: bool = False

class ChatRequest(BaseModel):
    message: str
    context_file: Optional[str] = None
    context_content: Optional[str] = None

class WorkflowExecute(BaseModel):
    config_path: str

# --- Helpers ---

def get_safe_path(path: str) -> str:
    # Ensure path is relative and within workspace
    base_dir = os.path.abspath(WORKSPACE_DIR)
    safe_path = os.path.abspath(os.path.join(base_dir, path.lstrip("/").lstrip("\\")))
    if not safe_path.startswith(base_dir):
         nexus_logger.log_fs_event("ACCESS_DENIED", path, success=False, error="Path outside workspace")
         raise HTTPException(status_code=403, detail="Access denied")
    return safe_path

def build_tree(path: str):
    tree = []
    try:
        for entry in os.scandir(path):
            if entry.name == ".git" or entry.name == "__pycache__":
                continue
            item = {"name": entry.name}
            if entry.is_dir():
                item["type"] = "dir"
                item["children"] = build_tree(entry.path)
            else:
                item["type"] = "file"
            tree.append(item)
    except Exception as e:
        nexus_logger.log_error("BUILD_TREE", e, {"path": path})
    return tree

# --- Workspace API ---

@app.get("/api/v1/workspace/tree")
async def get_workspace_tree():
    return build_tree(WORKSPACE_DIR)

@app.get("/api/v1/workspace/file")
async def get_file(path: str = Query(...)):
    safe_path = get_safe_path(path)
    if not os.path.exists(safe_path) or os.path.isdir(safe_path):
        nexus_logger.log_fs_event("READ", path, success=False, error="File not found")
        raise HTTPException(status_code=404, detail="File not found")
    
    try:
        with open(safe_path, "r", encoding="utf-8") as f:
            content = f.read()
            nexus_logger.log_fs_event("READ", path, success=True)
            return {"content": content}
    except Exception as e:
        nexus_logger.log_error("READ_FILE", e, {"path": path})
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/api/v1/workspace/file")
async def update_file(data: FileUpdate):
    safe_path = get_safe_path(data.path)
    try:
        os.makedirs(os.path.dirname(safe_path), exist_ok=True)
        with open(safe_path, "w", encoding="utf-8") as f:
            f.write(data.content)
        nexus_logger.log_fs_event("UPDATE", data.path, success=True)
        return {"detail": "File updated"}
    except Exception as e:
        nexus_logger.log_fs_event("UPDATE", data.path, success=False, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/workspace/file")
async def create_file(data: FileCreate):
    safe_path = get_safe_path(data.path)
    try:
        if data.is_folder:
            os.makedirs(safe_path, exist_ok=True)
            nexus_logger.log_fs_event("CREATE_DIR", data.path, success=True)
        else:
            os.makedirs(os.path.dirname(safe_path), exist_ok=True)
            with open(safe_path, "a") as f:
                pass
            nexus_logger.log_fs_event("CREATE_FILE", data.path, success=True)
        return {"detail": "Created"}
    except Exception as e:
        nexus_logger.log_fs_event("CREATE", data.path, success=False, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/v1/workspace/file")
async def delete_file(path: str = Query(...)):
    safe_path = get_safe_path(path)
    if not os.path.exists(safe_path):
        nexus_logger.log_fs_event("DELETE", path, success=False, error="Not found")
        raise HTTPException(status_code=404, detail="Not found")
    
    try:
        if os.path.isdir(safe_path):
            shutil.rmtree(safe_path)
        else:
            os.remove(safe_path)
        nexus_logger.log_fs_event("DELETE", path, success=True)
        return {"detail": "Deleted"}
    except Exception as e:
        nexus_logger.log_fs_event("DELETE", path, success=False, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))

# --- Copilot API ---

@app.post("/api/v1/copilot/chat")
async def copilot_chat(data: ChatRequest):
    nexus_logger.log_event("COPILOT", "CHAT_REQUEST", {"context_file": data.context_file})
    # Run orchestration plan based on user chat
    try:
        # For prototype, we trigger planning and return results
        results = await orchestrator.plan_and_execute(data.message, data.context_content)
        return {"text": f"NEXUS Orchestrator completed the plan. Summary: {list(results.values())[-1]}"}
    except Exception as e:
        return {"text": f"Orchestration failed: {str(e)}"}

# --- Workflow API ---

@app.post("/api/v1/workflow/execute")
async def execute_workflow(data: WorkflowExecute):
    job_id = f"job-{int(time.time())}"
    nexus_logger.log_workflow_event("START", job_id, {"config": data.config_path})
    
    safe_path = get_safe_path(data.config_path)
    if not os.path.exists(safe_path):
        raise HTTPException(status_code=404, detail="Workflow file not found")
        
    try:
        with open(safe_path, "r") as f:
            content = f.read()
        
        # Fire-and-forget orchestration
        asyncio.create_task(orchestrator.plan_and_execute(f"Execute workflow from file: {data.config_path}", content))
        
        return {"job_id": job_id}
    except Exception as e:
        nexus_logger.log_error("WORKFLOW_TRIGGER", e, {"config": data.config_path})
        raise HTTPException(status_code=500, detail="Failed to trigger workflow")

@app.get("/api/v1/workflow/status/{job_id}")
async def get_workflow_status(job_id: str):
    # This will be replaced by the SSE stream in Phase 2
    return {
        "status": "running", 
        "active_nodes": [],
        "job_id": job_id
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
