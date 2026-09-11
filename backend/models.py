from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from enum import Enum

class NodeStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    PAUSED = "paused"
    SKIPPED = "skipped"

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
    skills: List[str] = []
    inputs: List[str] = []
    outputs: List[str] = []

class WorkflowExecute(BaseModel):
    config_path: str

class ChatRequest(BaseModel):
    message: str
    context_file: Optional[str] = None
    context_content: Optional[str] = None
    history: List[Dict[str, Any]] = []

# --- DAG Proposal & Node Schemas (TASK-02) ---

class DAGNode(BaseModel):
    id: str
    label: str
    node_type: str = "MAIN"  # MAIN, ACTION, CRITIC, SUMMARY, UNIVERSAL, BREAKPOINT
    model: str = "llama-3.3-70b-versatile"
    instruction: str = ""
    tool_requirements: List[str] = []
    dependencies: List[str] = []
    is_breakpoint: bool = False
    status: NodeStatus = NodeStatus.PENDING
    meta: Dict[str, Any] = Field(default_factory=dict)

class DAGEdge(BaseModel):
    id: str
    source: str
    target: str
    animated: bool = True
    label: Optional[str] = None
    data: Dict[str, Any] = Field(default_factory=dict)

class DAGProposal(BaseModel):
    name: str
    description: str
    nodes: List[DAGNode] = []
    edges: List[DAGEdge] = []
    tool_requirements: List[str] = []

# --- Breakpoint & Execution Control (TASK-08) ---

class BreakpointResumeRequest(BaseModel):
    job_id: str
    node_id: Optional[str] = None
    approved: bool = True
    feedback: Optional[str] = None

# --- Dynamic Output Widget Schemas (TASK-17) ---

class WidgetMetric(BaseModel):
    label: str
    value: Any
    change: Optional[str] = None
    trend: Optional[str] = None  # "up", "down", "neutral"

class WidgetTable(BaseModel):
    headers: List[str]
    rows: List[List[Any]]

class WidgetChart(BaseModel):
    chart_type: str = "bar"  # "bar", "line", "pie"
    labels: List[str] = []
    datasets: List[Dict[str, Any]] = []

class WidgetData(BaseModel):
    job_id: str
    title: str
    summary: str
    metrics: List[WidgetMetric] = []
    table: Optional[WidgetTable] = None
    chart: Optional[WidgetChart] = None
    actions: List[str] = []
