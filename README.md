# ⚡ NEXUS: AI CI/CD Pipeline & Multi-Agent Flow Engine

> **🚧 IMPORTANT: WORK IN PROGRESS (WIP)**  
> This project is actively under development, and several core orchestration modules are evolving. Below is the current architecture overview, setup instructions, and priority roadmap items for the team.

---

## 📌 About the Project

**NEXUS** is an AI CI/CD Pipeline and visual orchestration platform for multi-agent LLM workflows. The system brings together:
* **DAG Orchestrator & Graph Compiler:** Compiles and executes structured Directed Acyclic Graph (DAG) task pipelines.
* **ReAct Loop & Consensus Engine:** Manages autonomous agent reasoning cycles, dynamic tool generation, and multi-agent consensus validation.
* **Visual Flow Studio:** A React-based canvas for designing agent workflows, configuring nodes, and monitoring execution flows in real time.

---

## 🏗 Architecture & Repository Structure

The codebase is organized into modular subsystems: **Core Engine**, **Backend API**, **Frontend Canvas**, and **DevOps/Infrastructure**.

```text
nexus/
├── backend/                  # API Server and messaging integrations
│   ├── main.py               # FastAPI entry point / web server
│   ├── models.py             # Data schemas and Pydantic models
│   ├── kafka_producer.py     # Asynchronous event streaming
│   └── logger.py             # System logging utility
│
├── engine/                   # Core multi-agent orchestration engine
│   ├── dag_orchestrator.py   # DAG pipeline management and execution
│   ├── graph_compiler.py     # Workflow compilation logic
│   ├── react_loop.py         # Main ReAct (Reason + Act) agent loop
│   ├── consensus.py          # Multi-agent consensus and validation
│   ├── copilot.py            # AI assistant / copilot logic
│   └── tool_generator.py     # Dynamic tool generation and binding
│
├── tools/                    # Built-in agent tools
│   ├── base_tool.py          # Abstract base tool interface
│   ├── file_system.py        # File system operations
│   ├── http_request.py       # HTTP request sender
│   ├── python_executor.py    # Safe Python code execution
│   └── web_search.py         # Web search capabilities
│
├── vector_db/                # Vector storage and tool discovery
│   ├── memory.py             # Vector database memory management
│   └── tool_registry.py      # Available tool registration and lookup
│
├── workspace/custom_tools/   # Experimental and agent-generated tools (v0)
│
├── src/                      # Frontend UI (React + Vite + Tailwind CSS)
│   ├── components/
│   │   ├── flow/             # FlowCanvas and custom nodes (MainNode, CriticNode, SummaryNode, UniversalAgentNode)
│   │   └── layout/           # Sidebar, ProjectDashboard, CopilotPanel, ConfigPanel
│   └── store/useStore.js     # Global application state
│
├── k8s/                      # Kubernetes manifests (Deployment & Service)
├── Dockerfile, docker-compose.yml # Containerization and multi-service orchestration
└── NEXUS_ARCHITECTURE_v3.md  # Architectural reference and system specifications
```

## 🚧 Current Status (WIP) & Team Roadmap

We are currently stabilizing the core engine and connecting the frontend flow canvas with the backend execution state.

### ✅ What's Implemented:

- Core **ReAct loop** (`react_loop.py`) and standard interfaces for essential tools (`python_executor`, `web_search`, `file_system`).
    
- Frontend flow canvas (`FlowCanvas.jsx`) supporting custom nodes: `CriticNode`, `MainNode`, `SummaryNode`, and `UniversalAgentNode`.
    
- Containerized environment setup via `docker-compose.yml` and deployment manifests in `k8s/`.
    
- Dynamic tool sandbox and experimental scripts located in `workspace/custom_tools/`.
    

### 🔄 Active Development (WIP / Priority Tasks):

1. **DAG Orchestrator & Graph Compiler (`engine/`)**:
    
    - [ ] Synchronize DAG execution states with Kafka event streams (`kafka_producer.py`).
        
    - [ ] Enhance error handling and fallback strategies within the consensus mechanism (`consensus.py`).
        
2. **Vector Memory & Tool Discovery (`vector_db/`)**:
    
    - [ ] Optimize tool retrieval and indexing within `tool_registry.py`.
        
    - [ ] Improve context persistence between sequential ReAct execution steps.
        
3. **UI / Store Integration (`src/`)**:
    
    - [ ] Connect `useStore.js` with backend real-time streams to display node execution progress on the canvas.
        
    - [ ] Fine-tune the configuration panel (`ConfigPanel.jsx`) for real-time LLM parameter adjustments.
        

## 🚀 Quick Start (Local Setup)

### 1. Prerequisites

- **Docker & Docker Compose** (recommended)
    
- **Python 3.10+**
    
- **Node.js 18+ & npm**
    

### 2. Environment Setup

Copy the example environment configuration and add your required API keys:

Bash

```
cp .env.example .env
# Edit .env with appropriate LLM API keys and environment variables
```

### 3. Run with Docker Compose (Backend + Worker + Frontend)

Bash

```
docker-compose up --build -d
```

### 4. Alternative Development Setup (Dev Mode)

**Backend Service (FastAPI / Engine):**

Bash

```
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

**Frontend Studio (Vite + React):**

Bash

```
npm install🤝 Team Workflow & Guidelines

1. **Architecture Specs:** Before modifying workflow compilation or ReAct loop logic, please review `NEXUS_ARCHITECTURE_v3.md` and `final_architecture.md`.
    
2. **Custom Tools:** Keep new or experimental tool implementations inside `workspace/custom_tools/` with a version suffix (e.g., `_v0.py`) until they are tested and ready to be migrated into `tools/`.
    
3. **Branching & PRs:**
    
    - Name your feature branches clearly (e.g., `feature/dag-kafka-sync` or `wip/tool-registry-fix`).
        
    - Reference the specific WIP roadmap checklist item in your pull request description.