import { create } from 'zustand'
import { applyNodeChanges, applyEdgeChanges, addEdge } from 'reactflow'
import yaml from 'js-yaml'
import { CopilotAPI } from '../api/services'

const DEFAULT_MODELS = [
  { id: 'meta-llama/llama-4-scout-17b-16e-instruct', name: 'Llama 4 Scout (17B)', status: 'idle', latency: null, preview: '' },
  { id: 'llama-3.3-70b-versatile', name: 'Llama 3.3 (70B)', status: 'idle', latency: null, preview: '' },
  { id: 'qwen/qwen3-32b', name: 'Qwen 3 (32B)', status: 'idle', latency: null, preview: '' },
  { id: 'openai/gpt-oss-120b', name: 'OpenAI GPT-OSS (120B)', status: 'idle', latency: null, preview: '' },
  { id: 'llama-3.1-8b-instant', name: 'Consensus Judge (Llama 3.1 8B)', status: 'idle', latency: null, preview: '' },
];

const useStore = create((set, get) => ({
  // --- НАВІГАЦІЯ ТА ВКЛАДКИ ---
  activeTab: 'canvas', // 'canvas' | 'consensus' | 'config' | 'widget'
  setActiveTab: (tab) => set({ activeTab: tab }),

  // --- СПОВІЩЕННЯ ---
  notifications: [],
  addNotification: (message, type = 'error') => {
    const id = Date.now();
    set((state) => ({ notifications: [...(state.notifications || []), { id, message, type }] }));
    setTimeout(() => {
      set((state) => ({ notifications: state.notifications.filter(n => n.id !== id) }));
    }, 4000);
  },

  // --- ПРОЄКТИ / ДАШБОРД ---
  projects: [],
  activeProjectId: null,

  createProject: (name) => {
    const currentProjects = get().projects || [];
    const newProject = {
      id: `proj-${Date.now()}`,
      name: name || `NEXUS Project #${currentProjects.length + 1}`,
      createdAt: new Date().toISOString(),
      updatedAt: new Date().toISOString()
    };

    set((state) => ({ projects: [...(state.projects || []), newProject] }));
    get().selectProject(newProject.id);
  },

  selectProject: (id) => {
    set({
      activeProjectId: id,
      executionStatus: 'idle',
      nodes: [],
      edges: [],
      selectedNodeData: null,
      selectedEdgeData: null,
      messages: [{ role: 'model', text: 'Проєкт активовано. Очікую ваш запит у чаті Копілота.' }],
      isThinking: false,
      pollIntervalId: null,
      activeAnalysisId: null,
      currentJobId: null,
      activeTab: 'canvas',
      brainstormingStatus: DEFAULT_MODELS.map(m => ({ ...m }))
    });
  },

  closeProject: () => set({ activeProjectId: null }),

  // --- СЕСІЇ (АНАЛІЗИ) ---
  analyses: [],
  activeAnalysisId: null,
  currentJobId: null,

  createNewAnalysis: () => {
    if (get().pollIntervalId) clearTimeout(get().pollIntervalId);
    const safeAnalyses = get().analyses || [];
    const newId = `analysis-${Date.now().toString(36)}`;

    set({
      analyses: [...safeAnalyses, { id: newId, name: `Аналіз #${safeAnalyses.length + 1}` }],
      activeAnalysisId: newId,
      executionStatus: 'idle',
      nodes: [],
      edges: [],
      selectedNodeData: null,
      selectedEdgeData: null,
      messages: [{ role: 'model', text: 'Нову сесію створено. Опишіть ціль для автономного агента.' }],
      isThinking: false,
      pollIntervalId: null,
      currentJobId: null
    });
  },

  // --- СТАН ГРАФА (REACT FLOW) ---
  nodes: [],
  edges: [],
  selectedNodeData: null,
  selectedEdgeData: null,
  executionStatus: 'idle',
  isThinking: false,
  pollIntervalId: null,

  onNodesChange: (changes) => set({ nodes: applyNodeChanges(changes, get().nodes) }),
  onEdgesChange: (changes) => set({ edges: applyEdgeChanges(changes, get().edges) }),
  
  // Інтерактивне ручне з'єднання нод (TASK-06)
  onConnect: (connection) => {
    set({
      edges: addEdge({
        ...connection,
        animated: true,
        style: { stroke: '#3b82f6', strokeWidth: 2 }
      }, get().edges)
    });
  },

  setSelectedNode: (nodeId) => {
    const node = get().nodes.find(n => n.id === nodeId);
    if (node) {
      set({ 
        selectedNodeData: { 
          ...(node.data?.meta || {}), 
          id: node.id,
          label: node.data?.label || node.id,
          model: node.data?.model || 'llama-3.3-70b-versatile',
          status: node.data?.status || 'pending',
          is_breakpoint: !!node.data?.is_breakpoint,
          tool_requirements: node.data?.tool_requirements || ['*']
        }, 
        selectedEdgeData: null 
      });
    }
  },

  setSelectedEdge: (edgeId) => {
    const edge = get().edges.find(e => e.id === edgeId);
    if (edge) set({ selectedEdgeData: { ...edge.data, id: edge.id }, selectedNodeData: null });
  },

  // Зміна моделі для конкретної ноди (TASK-07)
  updateNodeModel: (nodeId, newModel) => {
    set((state) => {
      const updatedNodes = state.nodes.map((node) => {
        if (node.id === nodeId) {
          return {
            ...node,
            data: {
              ...node.data,
              model: newModel,
              meta: { ...(node.data?.meta || {}), model: newModel }
            }
          };
        }
        return node;
      });

      const updatedSelected = state.selectedNodeData?.id === nodeId
        ? { ...state.selectedNodeData, model: newModel }
        : state.selectedNodeData;

      return { nodes: updatedNodes, selectedNodeData: updatedSelected };
    });
  },

  // Перемикання точки зупину (Breakpoint) на ноді (TASK-08)
  toggleNodeBreakpoint: (nodeId) => {
    set((state) => {
      const updatedNodes = state.nodes.map((node) => {
        if (node.id === nodeId) {
          const currentBp = !!node.data?.is_breakpoint;
          return {
            ...node,
            data: {
              ...node.data,
              is_breakpoint: !currentBp
            }
          };
        }
        return node;
      });

      const updatedSelected = state.selectedNodeData?.id === nodeId
        ? { ...state.selectedNodeData, is_breakpoint: !state.selectedNodeData.is_breakpoint }
        : state.selectedNodeData;

      return { nodes: updatedNodes, selectedNodeData: updatedSelected };
    });
  },

  // --- BRAINSTORMING / CONSENSUS MODEL ZOO STATE (TASK-05) ---
  brainstormingStatus: DEFAULT_MODELS.map(m => ({ ...m })),

  updateModelStatus: (modelId, status, latency = null, preview = '') => {
    set((state) => ({
      brainstormingStatus: state.brainstormingStatus.map(m => 
        (m.id === modelId || m.id.includes(modelId)) 
          ? { ...m, status, latency: latency || m.latency, preview: preview || m.preview } 
          : m
      )
    }));
  },

  resetBrainstorming: () => {
    set({ brainstormingStatus: DEFAULT_MODELS.map(m => ({ ...m })) });
  },

  // --- BREAKPOINT EXECUTION CONTROL (TASK-08) ---
  resumeExecution: async (jobId, approved = true, feedback = null) => {
    const id = jobId || get().currentJobId;
    if (!id) return;

    try {
      const baseUrl = window.location.hostname === 'localhost' ? 'http://localhost:8000' : '';
      const res = await fetch(`${baseUrl}/api/v1/agent/${id}/resume`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ job_id: id, approved, feedback })
      });
      const data = await res.json();
      get().addNotification(`Виконання відновлено (${approved ? 'Схвалено' : 'Відхилено'})`, 'success');
      set({ executionStatus: 'processing' });
      return data;
    } catch (e) {
      console.error("Resume error:", e);
      get().addNotification("Не вдалося відновити виконання", "error");
    }
  },

  // --- DYNAMIC WIDGET DATA (TASK-17 / TASK-18) ---
  widgetData: null,
  isWidgetLoading: false,

  fetchWidgetData: async (jobId) => {
    const id = jobId || get().currentJobId;
    if (!id) return;

    set({ isWidgetLoading: true });
    try {
      const baseUrl = window.location.hostname === 'localhost' ? 'http://localhost:8000' : '';
      const res = await fetch(`${baseUrl}/api/v1/widget/${id}/data`);
      if (res.ok) {
        const data = await res.json();
        set({ widgetData: data, isWidgetLoading: false });
      } else {
        set({ isWidgetLoading: false });
      }
    } catch (e) {
      console.error("Fetch widget error:", e);
      set({ isWidgetLoading: false });
    }
  },

  // --- ЧАТ КОПІЛОТА ---
  messages: [{ role: 'model', text: 'Систему ініціалізовано. Опишіть задачу.' }],

  sendMessage: async (text) => {
    if (!get().activeAnalysisId) get().createNewAnalysis();

    const currentMessages = get().messages || [];
    const history = currentMessages.map(m => ({ role: m.role, text: m.text }));

    set((state) => ({
      messages: [...(state.messages || []), { role: 'user', text }],
      executionStatus: 'processing',
      isThinking: true,
      nodes: [],
      edges: []
    }));

    get().resetBrainstorming();

    try {
      const response = await CopilotAPI.chat(text, "", "", history);
      const responseText = response.text || response;
      const jobId = response.job_id;
      
      set((state) => ({
        messages: [...(state.messages || []), { role: 'model', text: responseText }],
        isThinking: false,
        currentJobId: jobId || state.currentJobId
      }));

      const match = responseText.match(/widget\/([a-f0-9-]+)/);
      const resolvedJobId = jobId || (match && match[1]);
      if (resolvedJobId) {
        set({ currentJobId: resolvedJobId });
        get().startSSEStream(resolvedJobId);
        get().fetchWidgetData(resolvedJobId);
      }
    } catch (error) {
      console.error("Помилка API:", error);
      set({ isThinking: false });
      get().addNotification("Помилка зв'язку з Копілотом", "error");
    }
  },

  // --- SSE STREAMING ---
  eventSource: null,
  startSSEStream: (jobId) => {
    get().stopSSEStream();
    const baseUrl = window.location.hostname === 'localhost' ? 'http://localhost:8000' : '';
    const es = new EventSource(`${baseUrl}/api/v1/stream/${jobId}`);
    
    es.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        
        if (data.event === 'graph_update') {
          const { nodes, edges } = data.payload || {};
          if (Array.isArray(nodes)) {
            const currentNodes = get().nodes || [];
            set({ 
              nodes: nodes.map((n, idx) => {
                const existing = currentNodes.find(existingNode => existingNode.id === n.id);
                return {
                  id: n.id,
                  type: n.node_type === 'CRITIC' ? 'critic' : n.node_type === 'SUMMARY' ? 'summary' : 'main',
                  position: existing?.position || { x: 250, y: idx * 180 + 50 },
                  data: { 
                    label: n.label || n.id, 
                    status: n.status, 
                    model: n.model || 'llama-3.3-70b-versatile',
                    is_breakpoint: !!n.is_breakpoint,
                    meta: n.actions?.[0] || n.meta || {} 
                  }
                };
              }),
              edges: (edges || []).map(e => ({ ...e, animated: true }))
            });
          }
        }
        
        if (data.event === 'model_zoo_event') {
          const item = data.payload || {};
          const stepType = item.step_type;
          const content = item.content || {};
          const model = content.model || item.model;
          if (model) {
            const status = stepType === 'model_started' ? 'thinking' : stepType === 'model_completed' ? 'completed' : 'failed';
            get().updateModelStatus(model, status, content.latency_ms, content.preview || content.error);
          }
        }

        if (data.event === 'breakpoint_paused') {
          set({ executionStatus: 'paused' });
          get().addNotification("⏸️ Досягнуто Breakpoint. Потрібне схвалення користувача.", "info");
        }

        if (data.event === 'status_update') {
          set({ executionStatus: data.payload });
          if (data.payload === 'completed') {
            set({ isThinking: false });
            get().fetchWidgetData(jobId);
          }
        }
      } catch (err) {
        console.error("SSE parse error:", err);
      }
    };
    set({ eventSource: es });
  },

  stopSSEStream: () => {
    if (get().eventSource) {
      get().eventSource.close();
      set({ eventSource: null });
    }
  },

  // --- ГЕНЕРАТОР ГРАФА З YAML ---
  renderYamlTrace: (realYamlString) => {
    try {
      const data = yaml.load(realYamlString);
      const parsedNodes = (data.nodes || []).map((n, idx) => ({
        id: n.id,
        type: n.type || 'customNode',
        position: { x: 250, y: idx * 180 + 50 },
        data: { label: n.id, status: n.status, meta: n.meta, model: n.model }
      }));

      const parsedEdges = (data.edges || []).map((e, idx) => ({
        id: `e-${idx}`,
        source: e.source,
        target: e.target,
        animated: true,
        data: e.data,
        style: { stroke: e.source?.includes('validator') ? '#ef4444' : '#10b981', strokeWidth: 2 }
      }));

      set({
        nodes: parsedNodes,
        edges: parsedEdges,
        executionStatus: 'completed',
        isThinking: false,
        messages: [...(get().messages || []), { role: 'model', text: "Аналіз завершено. Граф успішно синхронізовано!" }]
      });
    } catch (e) {
      console.error("Помилка парсингу YAML:", e);
      get().addNotification("Невалідний формат YAML", "error");
    }
  }
}));

export default useStore;