import { create } from 'zustand'
import { applyNodeChanges, applyEdgeChanges, addEdge } from 'reactflow'
import yaml from 'js-yaml'
import { WorkspaceAPI, CopilotAPI, WorkflowAPI } from '../api/services'

const useStore = create((set, get) => ({
  // UI State
     projects: [],
  activeProjectId: null,

  createProject: (name) => {
    const newProject = {
      id: `proj-${Date.now()}`,
      name: name || `XAI Project #${(get().projects || []).length + 1}`,
      createdAt: new Date().toISOString(),
      updatedAt: new Date().toISOString()
    };

    set((state) => ({
      projects: [...(state.projects || []), newProject]
    }));

    get().selectProject(newProject.id);
  },

  selectProject: (id) => {
    set({
      activeProjectId: id,
      executionStatus: 'idle',
      nodes: [],
      edges: [],
      selectedNodeData: null,
      messages: [{ role: 'model', text: 'Проєкт активовано. Очікую ваш запит у чаті.' }],
      isThinking: false,
      pollIntervalId: null,
      activeAnalysisId: null
    });
  },

  closeProject: () => {
    set({ activeProjectId: null });
  },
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
      set({ tree: [] }); 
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
      set({ currentJobId: response.job_id, isWorkflowRunning: true });

      if (get().pollIntervalId) {
        clearInterval(get().pollIntervalId);
      }

      const intervalId = setInterval(async () => {
        try {
          const statusData = await WorkflowAPI.getStatus(response.job_id);
          
          if (statusData.active_nodes) {
             set((state) => ({
                 nodes: state.nodes.map(n => ({
                    ...n,
                    data: {
                       ...n.data,
                       status: statusData.active_nodes.includes(n.id) ? 'running' : 'idle'
                    }
                 }))
             }))
          }

          if (statusData.status === 'completed' || statusData.status === 'failed') {
             clearInterval(get().pollIntervalId);
             set({ isWorkflowRunning: false, pollIntervalId: null });
             if (statusData.status === 'failed') {
                get().addNotification("Workflow execution failed.", "error");
             } else {
                get().addNotification("Workflow completed successfully.", "success");
             }
             
             set((state) => ({
                 nodes: state.nodes.map(n => ({ ...n, data: { ...n.data, status: 'idle' } }))
             }))
          }
        } catch (pollErr) {
           clearInterval(get().pollIntervalId);
           set({ isWorkflowRunning: false, pollIntervalId: null });
        }
      }, 1500);

      set({ pollIntervalId: intervalId });
    } catch (e) {
      console.error("Failed to execute workflow", e);
    }
  },

  // Chat State
  messages: [
    { role: 'model', text: 'Систему ініціалізовано (REST). Граф готовий до роботи.' }
  ],
  isThinking: false,

  sendMessage: async (text) => {
    // Зберігаємо історію до додавання нового повідомлення
    const currentMessages = get().messages;
    const history = currentMessages.map(m => ({ role: m.role, text: m.text }));

    set((state) => ({ 
      messages: [...state.messages, { role: 'user', text }],
      isThinking: true 
    }))

    try {
      const { activeFilePath, fileContent } = get();
      // Передаємо history 4-м аргументом!
      const response = await CopilotAPI.chat(text, activeFilePath || "", fileContent, history);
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
          instruction: node.instruction || ''
        },
        tools: node.tools || []
      }))

      const newEdges = (data.edges || []).map((edge, index) => ({
        id: `e-\${edge.source}-\${edge.target}-\${index}`,
        source: edge.source,
        target: edge.target,
        animated: true,
        style: { stroke: edge.source.includes('main') ? '#ef4444' : '#eab308', strokeWidth: 1.5 },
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
      tools: n.tools || [],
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
