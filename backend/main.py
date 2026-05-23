import os
import json
import logging
import sys
import uuid
import asyncio
from typing import List
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, status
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

# Kafka producer configuration
kafka_producer = Producer({'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")})

# Create directories if they don't exist
os.makedirs(CONFIG_DIR, exist_ok=True)
os.makedirs(WORKSPACE_DIR, exist_ok=True)

# Initialize the ToolRegistry instance
# Note: In a production app, these might come from environment variables
tool_registry = ToolRegistry(
    host=os.getenv("QDRANT_HOST", "localhost"),
    port=int(os.getenv("QDRANT_PORT", 6333))
)

# Фоновий процес для прослуховування кроків від воркерів Іллі
async def listen_to_agent_steps():
    conf = {
        'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"),
        'group.id': 'fastapi-frontend-bridge',
        'auto.offset.reset': 'latest'
    }
    consumer = Consumer(conf)
    consumer.subscribe(['agent-steps'])
    
    print("📡 FastAPI Consumer слухає топік 'agent-steps'...")
    try:
        while True:
            # Poll Kafka in a separate thread to not block the event loop
            msg = await asyncio.to_thread(consumer.poll, 0.5)
            if msg is None:
                continue
            if msg.error():
                continue
            
            # Парсимо повідомлення від Іллі
            try:
                data = json.loads(msg.value().decode('utf-8'))
                job_id = data.get("task_id")
                
                if job_id:
                    if job_id not in WORKFLOW_STATUSES:
                        WORKFLOW_STATUSES[job_id] = {"status": "processing", "active_nodes": [], "logs": []}
                    
                    # Оновлюємо статус на основі повідомлень Іллі
                    step_type = data.get("step_type")
                    if step_type == "error":
                        WORKFLOW_STATUSES[job_id]["status"] = "failed"
                    elif step_type == "final_answer":
                        WORKFLOW_STATUSES[job_id]["status"] = "completed"
                    else:
                        WORKFLOW_STATUSES[job_id]["status"] = "processing"
                        
                    WORKFLOW_STATUSES[job_id]["logs"].append(data)
            except Exception as e:
                print(f"Error processing Kafka message: {e}")
    except Exception as e:
        print(f"Помилка Kafka Consumer у FastAPI: {e}")
    finally:
        consumer.close()

# Use lifespan to perform logic during application startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- Step 1: Automatic tool registration on startup ---
    try:
        # We need to pass an instance of the tool, not the class
        tool_registry.register_tool(WebSearchTool())
        nexus_logger.log_event(
            "SYSTEM",
            "Tools Auto-registration",
            {"tools": ["WebSearchTool"], "status": "success"}
        )
    except Exception as e:
        nexus_logger.log_error("Startup Tool Registration", e)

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
# NEW: Tool Discovery Endpoints
# ==========================================

@app.get("/api/v1/tools/search")
async def search_tools(q: str):
    """
    Приймає текстовий запит, викликає пошук у реєстрі інструментів
    і повертає JSON-список OpenAI-сумісних схем.
    """
    nexus_logger.log_event("API", "Tool search requested", {"query": q})
    try:
        # Use the instance 'tool_registry' instead of the class
        matched_tools = tool_registry.search_tools(q)
        nexus_logger.log_event("API", "Tool search completed", {"query": q, "count": len(matched_tools)})
        return matched_tools
    except Exception as e:
        nexus_logger.log_error("Tool Search Error", e, {"query": q})
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error during tool search: {str(e)}"
        )


# ==========================================
# Helperss
# ==========================================

def get_safe_path(path: str) -> str:
    """
    Prevents Path Traversal vulnerabilities by ensuring the resulting path
    is strictly within the WORKSPACE_DIR.
    """
    if not path:
        raise HTTPException(status_code=400, detail="Path is required")

    # Normalize the path and join with workspace
    abs_workspace = os.path.abspath(WORKSPACE_DIR)
    requested_path = os.path.join(abs_workspace, path)
    abs_requested = os.path.abspath(requested_path)

    # Check if the absolute requested path starts with the absolute workspace path
    if not abs_requested.startswith(abs_workspace):
        nexus_logger.log_event("SECURITY", "Path Traversal Attempt", {"path": path}, level=logging.WARNING)
        raise HTTPException(status_code=403, detail="Access denied: Path is outside workspace")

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
    try:
        if not os.path.exists(WORKSPACE_DIR):
            return []
        return [get_workspace_node(os.path.join(WORKSPACE_DIR, c)) for c in os.listdir(WORKSPACE_DIR)]
    except Exception as e:
        nexus_logger.log_error("Get Workspace Tree", e)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/workspace/file")
async def get_file(path: str):
    full_path = get_safe_path(path)
    if not os.path.exists(full_path) or os.path.isdir(full_path):
        raise HTTPException(status_code=404, detail="File not found")
    try:
        with open(full_path, "r", encoding="utf-8") as f:
            return {"content": f.read()}
    except Exception as e:
        nexus_logger.log_error("Get File", e, {"path": path})
        raise HTTPException(status_code=500, detail=str(e))


@app.put("/api/v1/workspace/file")
async def update_file(payload: dict):
    path = payload.get("path")
    content = payload.get("content", "")
    full_path = get_safe_path(path)

    try:
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)
        nexus_logger.log_fs_event("update", path, success=True)
        return {"status": "success"}
    except Exception as e:
        nexus_logger.log_fs_event("update", path, success=False, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/workspace/file")
async def create_file(payload: dict):
    path = payload.get("path")
    is_folder = payload.get("is_folder", False)
    full_path = get_safe_path(path)

    try:
        if is_folder:
            os.makedirs(full_path, exist_ok=True)
        else:
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            with open(full_path, "w", encoding="utf-8") as f:
                f.write("")
        nexus_logger.log_fs_event("create", path, success=True)
        return {"status": "success"}
    except Exception as e:
        nexus_logger.log_fs_event("create", path, success=False, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/v1/workspace/file")
async def delete_file(path: str):
    full_path = get_safe_path(path)
    if not os.path.exists(full_path):
        raise HTTPException(status_code=404, detail="Not found")
    try:
        if os.path.isdir(full_path):
            import shutil
            shutil.rmtree(full_path)
        else:
            os.remove(full_path)
        nexus_logger.log_fs_event("delete", path, success=True)
        return {"status": "success"}
    except Exception as e:
        nexus_logger.log_fs_event("delete", path, success=False, error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/copilot/chat")
async def copilot_chat(data: ChatRequest):
    request_id = str(uuid.uuid4())
    
    payload = {
        "request_id": request_id,
        "message": data.message,
        "context_file": data.context_file,
        "context_content": data.context_content
    }
    
    try:
        kafka_producer.produce(
            "copilot-requests", 
            key=request_id, 
            value=json.dumps(payload).encode('utf-8')
        )
        kafka_producer.flush()
        
        nexus_logger.log_event("COPILOT", "CHAT_REQUEST_SENT_TO_KAFKA", {"request_id": request_id})
        return {"text": "Запит відправлено Оркестратору. Граф генерується..."}
    except Exception as e:
        nexus_logger.log_error("Copilot Chat Error", e)
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/workflow/execute")
async def execute_workflow(data: WorkflowExecute):
    job_id = f"job-{uuid.uuid4().hex[:8]}"
    safe_path = get_safe_path(data.config_path)
    
    # Читаємо YAML, який зберіг фронтенд
    try:
        with open(safe_path, "r", encoding="utf-8") as f:
            yaml_content = f.read()
    except Exception as e:
        nexus_logger.log_error("Read YAML Error", e, {"path": safe_path})
        raise HTTPException(status_code=404, detail="YAML файл не знайдено")

    # Формуємо payload для Іллі
    payload = {
        "task_id": job_id,
        "yaml_content": yaml_content
    }
    
    try:
        # Кидаємо в топік, як просив Ілля
        kafka_producer.produce(
            "workflow-execute-requests", 
            key=job_id, 
            value=json.dumps(payload).encode('utf-8')
        )
        kafka_producer.flush()
        
        # Ініціалізуємо статус
        WORKFLOW_STATUSES[job_id] = {"status": "processing", "active_nodes": [], "logs": []}
        nexus_logger.log_workflow_event("START", job_id, {"config": data.config_path})
        
        return {"job_id": job_id}
    except Exception as e:
        nexus_logger.log_error("Kafka Produce Error", e)
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/workflow/status/{job_id}")
async def get_workflow_status(job_id: str):
    nexus_logger.log_workflow_event("STATUS_CHECK", job_id)
    # Віддаємо те, що наш фоновий процес вичитав з Kafka від Іллі
    status_data = WORKFLOW_STATUSES.get(job_id, {
        "status": "pending", 
        "active_nodes": [],
        "job_id": job_id
    })
    return status_data


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)