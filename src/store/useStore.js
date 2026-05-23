import { create } from 'zustand'
import { applyNodeChanges, applyEdgeChanges, addEdge } from 'reactflow'
import yaml from 'js-yaml'
import { WorkspaceAPI, CopilotAPI, WorkflowAPI } from '../api/services'

const useStore = create((set, get) => ({
  // UI State
  activeTab: 'graph',
  setActiveTab: (tab) => set({ activeTab: tab }),

  // Notifications
  notifications: [],
  addNotification: (message, type = 'error') => {
    const id = Date.now();
    set((state) => ({ notifications: [...state.notifications, { id, message, type }] }));
    setTimeout(() => {
      set((state) => ({ notifications: state.notifications.filter(n => n.id !== id) }));
    }, 4000);
  },

  // File System State (REST Backed)
  tree: [],
  activeFilePath: null,
  fileContent: '',
  
  fetchWorkspace: async () => {
    try {
      const tree = await WorkspaceAPI.getTree();
      set({ tree: tree || [] });
    } catch (e) {
      console.error("Failed to fetch workspace", e);
      set({ tree: [] }); // Graceful degradation
    }
  },

  setActiveFile: async (path) => {
    set({ activeFilePath: path });
    try {
      const data = await WorkspaceAPI.getFile(path);
      set({ fileContent: data.content });
      if (path.endsWith('.yaml') || path.endsWith('.yml')) {
        get().syncYamlToGraph(data.content);
        set({ activeTab: 'graph' });
      } else {
        set({ activeTab: 'code' });
      }
    } catch (e) {
      console.error("Failed to fetch file", e);
    }
  },

  setFileContentLocally: (content) => {
    set({ fileContent: content });
  },

  updateActiveFile: async (content) => {
    const { activeFilePath } = get();
    if (!activeFilePath) return;
    try {
      await WorkspaceAPI.updateFile(activeFilePath, content);
      console.log(`Saved ${activeFilePath}`);
    } catch (e) {
      console.error("Failed to update file", e);
    }
  },

  createFile: async (path, isFolder) => {
    try {
      await WorkspaceAPI.createFile(path, isFolder);
      await get().fetchWorkspace();
    } catch (e) {
      console.error("Failed to create", e);
    }
  },

  deleteFile: async (path) => {
    try {
      await WorkspaceAPI.deleteFile(path);
      if (get().activeFilePath === path || get().activeFilePath?.startsWith(path + '/')) {
         set({ activeFilePath: null, fileContent: '' });
      }
      await get().fetchWorkspace();
    } catch (e) {
      console.error("Failed to delete", e);
    }
  },

  // Graph State
  nodes: [],
  edges: [],
  onNodesChange: (changes) => {
    set({
      nodes: applyNodeChanges(changes, get().nodes),
    })
    get().triggerAutoSync()
  },
  onEdgesChange: (changes) => {
    set({
      edges: applyEdgeChanges(changes, get().edges),
    })
    get().triggerAutoSync()
  },
  onConnect: (connection) => {
    set({
      edges: addEdge({ ...connection, animated: true, style: { stroke: connection.source.includes('main') ? '#ef4444' : '#eab308', strokeWidth: 1.5 } }, get().edges),
    })
    get().triggerAutoSync()
  },
  addNode: (node) => {
    set({ nodes: [...get().nodes, node] })
    get().triggerAutoSync()
  },
  
  triggerAutoSync: () => {
     const { activeFilePath, syncGraphToYaml } = get()
     if (activeFilePath && (activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml'))) {
       const yamlOutput = syncGraphToYaml()
       get().setFileContentLocally(yamlOutput)
       get().updateActiveFile(yamlOutput)
     }
  },

  setNodes: (nodes) => set({ nodes }),
  setEdges: (edges) => set({ edges }),

  // Workflow Execution State
  currentJobId: null,
  isWorkflowRunning: false,
  pollIntervalId: null,

  executeWorkflow: async () => {
    const { activeFilePath } = get();
    if (!activeFilePath || !(activeFilePath.endsWith('.yaml') || activeFilePath.endsWith('.yml'))) {
      get().addNotification("Please select a YAML workflow file first.", 'warning');
      return;
    }
    
    try {
      const response = await WorkflowAPI.execute(activeFilePath);
      const jobId = response.job_id;
      set({ currentJobId: jobId, isWorkflowRunning: true });

      // Connect to Real-Time SSE Stream
      const baseUrl = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';
      const eventSource = new EventSource(`${baseUrl}/workflow/stream/${jobId}`);
      
      eventSource.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data);
          
          set((state) => ({
            nodes: state.nodes.map(n => {
              if (n.id === data.node_id) {
                return {
                  ...n,
                  data: {
                    ...n.data,
                    status: data.type === 'EXECUTION_STARTED' ? 'running' : 
                            data.type === 'EXECUTION_COMPLETED' ? 'success' : 
                            data.type === 'ERROR' ? 'error' : n.data.status,
                    lastResult: data.content
                  }
                }
              }
              return n;
            })
          }));

          if (data.type === 'WORKFLOW_COMPLETED' || data.type === 'ERROR') {
            eventSource.close();
            set({ isWorkflowRunning: false });
            get().addNotification(
              data.type === 'ERROR' ? `Workflow failed: ${data.content}` : "Workflow completed successfully!", 
              data.type === 'ERROR' ? 'error' : 'success'
            );
          }
        } catch (e) {
          console.error("Failed to parse SSE event", e);
        }
      };

      eventSource.onerror = (err) => {
        console.error("SSE Connection Error", err);
        eventSource.close();
        set({ isWorkflowRunning: false });
      };
    } catch (e) {
      console.error("Failed to execute workflow", e);
      get().addNotification("Failed to start workflow. Is the backend running?", "error");
    }
  },

  // Chat State
  messages: [
    { role: 'model', text: 'Систему ініціалізовано (REST). Граф готовий до роботи.' }
  ],
  isThinking: false,

  sendMessage: async (text) => {
    set((state) => ({ 
      messages: [...state.messages, { role: 'user', text }],
      isThinking: true 
    }))

    try {
      const { activeFilePath, fileContent } = get();
      const response = await CopilotAPI.chat(text, activeFilePath || "", fileContent);
      set((state) => ({
        messages: [...state.messages, { role: 'model', text: response.text || response }],
        isThinking: false
      }))
    } catch (e) {
      set((state) => ({
        messages: [...state.messages, { role: 'model', text: 'Помилка з\'єднання з сервером Copilot.' }],
        isThinking: false
      }))
    }
  },

  // Sync Logic
  syncYamlToGraph: (yamlString) => {
    try {
      const data = yaml.load(yamlString)
      if (!data || typeof data !== 'object') return

      const newNodes = (data.nodes || []).map((node, index) => ({
        id: node.id,
        type: node.type || 'MAIN',
        position: node.position || { x: index * 300 + 100, y: 150 },
        data: { 
          label: node.id,
          model: node.model_config?.model || 'gemini-2.5-flash',
          instruction: node.instruction || '',
          logs: node.logs || []
        },
      }))

      const newEdges = (data.edges || []).map((edge, index) => ({
        id: \`e-\${edge.source}-\${edge.target}-\${index}\`,
        source: edge.source,
        target: edge.target,
        sourceHandle: edge.sourceHandle || 'bottom',
        targetHandle: edge.targetHandle || 'top',
        animated: true,
        style: { stroke: edge.source.includes('input') ? '#10b981' : edge.source.includes('qwen') || edge.source.includes('gemini') || edge.source.includes('groq') ? '#3b82f6' : '#a855f7', strokeWidth: 1.5 },
      }))

      set({ nodes: newNodes, edges: newEdges })
    } catch (e) {
      console.warn('YAML Parse Error (Graph sync paused until fixed):', e.message)
    }
  },

  syncGraphToYaml: () => {
    const { nodes, edges } = get()
    const cleanNodes = nodes.map(n => ({
      id: n.id,
      type: n.type,
      position: n.position,
      instruction: n.data.instruction,
      model_config: {
        model: n.data.model
      }
    }))
    const cleanEdges = edges.map(e => ({
      source: e.source,
      target: e.target
    }))
    
    const output = {
      name: 'agent_pipeline',
      nodes: cleanNodes,
      edges: cleanEdges
    }
    
    return yaml.dump(output)
  }
}))

export default useStore
