import os
import shutil
from typing import List, Optional
from fastapi import FastAPI, HTTPException, status, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from kafka_producer import emit_event
from logger import nexus_logger
import time

app = FastAPI(title="NEXUS IDE Orchestrator Backend")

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
    response = await call_next(request)
    duration = time.time() - start_time
    
    nexus_logger.log_api_event(
        method=request.method,
        endpoint=str(request.url.path),
        status_code=response.status_code,
        details={"duration_ms": round(duration * 1000, 2)}
    )
    return response

WORKSPACE_DIR = "./workspace"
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
    return {"text": "This is a mock AI response. I see you are working on " + (data.context_file or "nothing specific") + "."}

# --- Workflow API ---

@app.post("/api/v1/workflow/execute")
async def execute_workflow(data: WorkflowExecute):
    job_id = "mock-job-123"
    nexus_logger.log_workflow_event("START", job_id, {"config": data.config_path})
    try:
        emit_event("workflow_started", data.config_path)
        return {"job_id": job_id}
    except Exception as e:
        nexus_logger.log_error("WORKFLOW_TRIGGER", e, {"config": data.config_path})
        raise HTTPException(status_code=500, detail="Failed to trigger workflow")

@app.get("/api/v1/workflow/status/{job_id}")
async def get_workflow_status(job_id: str):
    nexus_logger.log_workflow_event("STATUS_CHECK", job_id)
    return {
        "status": "completed", 
        "active_nodes": [],
        "job_id": job_id
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
