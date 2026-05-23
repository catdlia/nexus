from pydantic import BaseModel
from typing import List, Dict, Any

class AgentConfig(BaseModel):
    llm_model: str
    system_prompt: str
    temperature: float
    max_steps: int

class AgentModel(BaseModel):
    agent_id: str
    name: str
    status: str
    config: AgentConfig
    skills: List[str]
    inputs: List[str]
    outputs: List[str]

class WorkflowExecute(BaseModel):
    config_path: str

class ChatRequest(BaseModel):
    message: str
    context_file: str = None
    context_content: str = None
    history: List[Dict[str, Any]] = []
