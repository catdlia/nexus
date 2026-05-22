from pydantic import BaseModel
from typing import List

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
