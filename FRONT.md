
# FRONTEND TECHNICAL ARCHITECTURE (React + Monaco + REST)

## 1. Overview

This document defines the highly detailed technical implementation strategy for the NEXUS IDE frontend. It transitions the visual prototype into a fully functional, production-ready React application. The architecture relies on strict component separation, bidirectional state synchronization between visual graphs and configuration files, and robust REST APIs.

## 2. Core Technology Stack & Libraries

* **Framework:** React 18 (Vite, TypeScript recommended for strict typing)
* **Styling:** Tailwind CSS + `clsx` & `tailwind-merge` (for dynamic glassmorphism class construction)
* **Code Editor:** `@monaco-editor/react` (v4.6+)
* **Graph Engine:** `reactflow` (v11+)
* **State Management:** `zustand` (v4+)
* **Data Parsing:** `js-yaml` (for serialization/deserialization)
* **Icons:** `lucide-react` (or inline SVGs matching the premium design)

## 3. Component Tree Architecture

The application should be heavily modularized.

```text
src/
├── components/
│   ├── layout/
│   │   ├── Sidebar.tsx        # File tree and workspace commands
│   │   ├── TopTabs.tsx        # Tab switching logic (Code vs Graph)
│   │   └── CopilotPanel.tsx   # Right-side AI chat interface
│   ├── editor/
│   │   └── MonacoWrapper.tsx  # Configured Monaco editor instance
│   ├── flow/
│   │   ├── FlowCanvas.tsx     # React Flow wrapper
│   │   ├── nodes/             # Custom glassmorphism node components
│   │   │   ├── MainNode.tsx
│   │   │   ├── SummaryNode.tsx
│   │   │   └── CriticNode.tsx
│   │   └── edges/             # Custom glowing edges
│   └── shared/
│       └── HexagonIcon.tsx    # Reusable UI assets

```

## 4. State Management (Zustand Store)

A single global store should manage the IDE state to prevent prop drilling.

```typescript
interface NexusStore {
  // UI State
  activeTab: 'code' | 'graph';
  setActiveTab: (tab: 'code' | 'graph') => void;
  
  // File System State
  activeFilePath: string | null;
  fileContent: string;
  setFileContent: (content: string) => void;
  
  // Graph State (React Flow)
  nodes: Node[];
  edges: Edge[];
  onNodesChange: (changes: NodeChange[]) => void;
  onEdgesChange: (changes: EdgeChange[]) => void;
  
  // Sync Logic
  syncYamlToGraph: (yamlString: string) => void;
  syncGraphToYaml: () => string; // Returns YAML string
}

```

## 5. Bidirectional Sync Logic (YAML <-> React Flow)

This is the most critical engineering challenge.

### A. YAML to Graph (Parsing)

Triggered when the user opens `agent_flow.yaml` or edits it in Monaco.

1. Use `js-yaml.load(yamlString)`.
2. Iterate over `parsedData.nodes`:
* Map `type` to React Flow `nodeTypes` (e.g., `MAIN` -> `MainNode`).
* Apply layout algorithm (e.g., `dagre`) or static predefined `x, y` positions if missing.
* Map `model`, `instruction` to `data` payload for the custom node component.


3. Iterate over `parsedData.edges`:
* Map `source` and `target` to React Flow edge format.
* Apply custom edge styling (e.g., animated glow).



### B. Graph to YAML (Serialization)

Triggered when the user drags a node, connects an edge, or clicks "Sync to YAML".

1. Extract relevant data from Zustand `nodes` array (ignoring UI-only props like `selected`, `dragging`).
2. Extract connections from `edges` array.
3. Construct a clean JS Object matching the `NODE_BLOCKS.md` schema.
4. Use `js-yaml.dump(cleanObject)` and send via `PUT /api/fs`.

## 6. Monaco Editor Deep Integration

* **Theme Initialization:** Hook into Monaco's `beforeMount` to define a custom theme (`NexusDark`) that matches `#0A0A0E` background and uses custom token colors for Python/YAML.
* **Auto-Resize:** Ensure `<Editor />` is wrapped in a container with `flex-1 overflow-hidden` and uses the `AutomaticLayout` prop.
* **Debounced Save:** Wrap the `onChange` event in a 1000ms debounce function to prevent spamming the REST API while the user types.

## 7. REST API Architecture (Strict Payloads)

### A. File System

* **`GET /api/fs/tree`**
* *Response:* `[{ "name": "core_logic", "type": "dir", "children": [...] }, ...]`


* **`GET /api/fs/file?path={string}`**
* *Response:* `{ "content": "import pandas...", "last_modified": 1715420000 }`


* **`PUT /api/fs/file`**
* *Payload:* `{ "path": "workflows/agent_flow.yaml", "content": "name: pipeline..." }`
* *Response:* `200 OK`



### B. Copilot & AI Execution

* **`POST /api/copilot/chat`**
* *Payload:* `{ "message": "Optimize this", "context": { "file": "main.py", "content": "..." } }`
* *Response:* `{ "role": "model", "text": "Here is the optimized code..." }`


* **`POST /api/workflow/execute`**
* *Payload:* `{ "entry_node": "node_main_1" }`
* *Response:* `{ "job_id": "job-12345" }`



### C. Execution Telemetry (Polling)

* **`GET /api/workflow/status?job_id=job-12345`** (Polled every 2s)
* *Response:*
```json
{
  "status": "running",
  "active_nodes": ["node_summary_1"],
  "logs": ["[10:00:01] MAIN finished", "[10:00:02] SUMMARY started"],
  "telemetry": { "tokens_used": 1540 }
}

```





## 8. Development Phasing for CLI Agent

**Instruct the AI CLI to build the app in the exact following order:**

1. **Phase 1: Foundation (Vite + Tailwind + Zustand)**
* Scaffold the app, set up Tailwind colors (`#0A0A0E`, `#10b981`, etc.).
* Create the base Layout (`Sidebar`, `CopilotPanel`, central area).
* Implement the Zustand store skeleton.


2. **Phase 2: Editor Integration**
* Integrate `@monaco-editor/react`.
* Implement custom theme and tab-switching logic.
* Mock the `GET /api/fs/file` to display dummy code.


3. **Phase 3: React Flow & Custom Nodes**
* Build the custom node components (`node-block` CSS class from prototype).
* Render static data in the Flow view.


4. **Phase 4: The YAML Bridge (The core feature)**
* Integrate `js-yaml`.
* Write the exact mapping functions: `parseYamlToGraph` and `serializeGraphToYaml`.
* Bind these functions to Monaco's `onChange` and React Flow's `onNodesChange`.


5. **Phase 5: Copilot & REST API**
* Build the Chat UI interactions.
* Hook up `fetch` requests for actual backend logic (or mock if backend is not ready).
* Implement the polling loop for execution status.



```

Сподіваюсь, цей варіант ідеально підійде для прямого копіювання у ваш проєкт. Успіхів з хакатоном!

```