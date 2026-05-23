import { create } from 'zustand'
import { applyNodeChanges, applyEdgeChanges } from 'reactflow'
import yaml from 'js-yaml'

const useStore = create((set, get) => ({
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
      name: name || `XAI Project #${currentProjects.length + 1}`,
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
      messages: [{ role: 'model', text: 'Проєкт активовано. Очікую ваш запит у чаті.' }],
      isThinking: false,
      pollIntervalId: null,
      activeAnalysisId: null
    });
  },

  closeProject: () => set({ activeProjectId: null }),

  // --- АНАЛІЗИ (Сесії всередині проєкту) ---
  analyses: [],
  activeAnalysisId: null,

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
      messages: [{ role: 'model', text: 'Нову сесію створено. Очікую ваш запит.' }],
      isThinking: false,
      pollIntervalId: null
    });
  },

  // --- СТАН ГРАФА ---
  nodes: [],
  edges: [],
  selectedNodeData: null,
  selectedEdgeData: null,
  executionStatus: 'idle',
  isThinking: false,
  pollIntervalId: null,

  onNodesChange: (changes) => set({ nodes: applyNodeChanges(changes, get().nodes) }),
  onEdgesChange: (changes) => set({ edges: applyEdgeChanges(changes, get().edges) }),

  setSelectedNode: (nodeId) => {
    const node = get().nodes.find(n => n.id === nodeId);
    if (node) set({ selectedNodeData: { ...node.data.meta, id: node.id }, selectedEdgeData: null });
  },

  setSelectedEdge: (edgeId) => {
    const edge = get().edges.find(e => e.id === edgeId);
    if (edge) set({ selectedEdgeData: { ...edge.data, id: edge.id }, selectedNodeData: null });
  },

  // --- ЧАТ ---
  messages: [{ role: 'model', text: 'Систему ініціалізовано. Опишіть задачу.' }],

  sendMessage: async (text) => {
    if (!get().activeAnalysisId) get().createNewAnalysis();

    // Зберігаємо історію до додавання нового повідомлення
    const currentMessages = get().messages || [];
    const history = currentMessages.map(m => ({ role: m.role, text: m.text }));

    set((state) => ({
      messages: [...(state.messages || []), { role: 'user', text }],
      executionStatus: 'processing',
      isThinking: true,
      nodes: [],
      edges: []
    }));

    try {
      // Використовуємо CopilotAPI для чату (синхронно тепер)
      const { CopilotAPI } = await import('../api/services');
      const response = await CopilotAPI.chat(text, "", "", history);
      
      const responseText = response.text || response;
      
      set((state) => ({
        messages: [...(state.messages || []), { role: 'model', text: responseText }],
        isThinking: false
      }));

      // Якщо AI тригернув виконання, він зазвичай повертає текст із посиланням на віджет або таск ID
      const match = responseText.match(/widget\/([a-f0-9-]+)/);
      if (match && match[1]) {
         const jobId = match[1];
         // Тут можна було б запустити SSE, але ми також маємо /orchestrator/run для сумісності
         // Запустимо "фіктивний" запуск оркестратора для сумісності з UI-компонентами
         get().startSSEStream(jobId);
      }

    } catch (error) {
      console.error("Помилка API:", error);
      set({ isThinking: false });
      get().addNotification("Помилка зв'язку з Копілотом", "error");
    }
  },

  // --- SSE STREAMING (Відновлено) ---
  eventSource: null,
  startSSEStream: (jobId) => {
    get().stopSSEStream();
    const baseUrl = window.location.hostname === 'localhost' ? 'http://localhost:8000' : '';
    const es = new EventSource(`${baseUrl}/api/v1/stream/${jobId}`);
    
    es.onmessage = (event) => {
      const data = JSON.parse(event.data);
      if (data.event === 'graph_update') {
        const { nodes, edges } = data.payload;
        set({ 
          nodes: nodes.map((n, idx) => ({
            id: n.id,
            type: n.node_type === 'CRITIC' ? 'critic' : n.node_type === 'SUMMARY' ? 'summary' : 'main',
            position: { x: 250, y: idx * 180 + 50 },
            data: { label: n.label, status: n.status, meta: n.actions[0] || {} }
          })),
          edges: edges.map(e => ({ ...e, animated: true }))
        });
      }
      if (data.event === 'status_update') {
        set({ executionStatus: data.payload });
        if (data.payload === 'completed') set({ isThinking: false });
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

  // --- ГЕНЕРАТОР ГРАФА ---
  // Тепер функція ПРИЙМАЄ реальний yaml від бекенду
  renderYamlTrace: (realYamlString) => {
    try {
      // Парсимо те, що прийшло від Іллі, а не мок!
      const data = yaml.load(realYamlString);

      const parsedNodes = data.nodes.map((n, idx) => ({
        id: n.id,
        type: n.type || 'customNode',
        position: { x: 250, y: idx * 180 + 50 }, // Якщо Ілля зможе генерувати x,y - взагалі топ
        data: { label: n.id, status: n.status, meta: n.meta }
      }));

      const parsedEdges = data.edges.map((e, idx) => ({
        id: `e-${idx}`,
        source: e.source,
        target: e.target,
        animated: true,
        data: e.data,
        style: { stroke: e.source.includes('validator') ? '#ef4444' : '#10b981', strokeWidth: 2 }
      }));

      set({
        nodes: parsedNodes,
        edges: parsedEdges,
        executionStatus: 'completed',
        isThinking: false,
        messages: [...(get().messages || []), { role: 'model', text: "Аналіз завершено. Граф побудовано на основі реальних даних!" }]
      });
    } catch (e) {
      console.error("Помилка парсингу реального YAML:", e);
      get().addNotification("Бекенд прислав невалідний YAML", "error");
    }
  }
}));

export default useStore;