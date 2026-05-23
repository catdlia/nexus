import { create } from 'zustand'
import { applyNodeChanges, applyEdgeChanges } from 'reactflow'
import yaml from 'js-yaml'
import { WorkspaceAPI, CopilotAPI, WorkflowAPI } from '../api/services'

const useStore = create((set, get) => ({
  // --- PROJECT MANAGEMENT STATE ---
  notifications: [],
  addNotification: (message, type = 'error') => {
    const id = Date.now();
    set((state) => ({ notifications: [...(state.notifications || []), { id, message, type }] }));
    setTimeout(() => {
      set((state) => ({ notifications: state.notifications.filter(n => n.id !== id) }));
    }, 4000);
  },
  projects: [],
  activeProjectId: null,

  createProject: (name) => {
    const newProject = {
      id: `proj-${Date.now()}`,
      name: name || `XAI Project #${get().projects.length + 1}`,
      createdAt: new Date().toISOString(),
      updatedAt: new Date().toISOString()
    };
    
    set((state) => ({
      projects: [...state.projects, newProject]
    }));
    
    get().selectProject(newProject.id);
  },

  selectProject: (id) => {
    // Reset workspace state for the selected project
    set({
      activeProjectId: id,
      executionStatus: 'idle',
      traceGraph: { nodes: [], edges: [] },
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

  // --- EXISTING WORKSPACE STATE ---
  analyses: [],
  activeAnalysisId: null,
  executionStatus: 'idle', 
  isThinking: false,
  pollIntervalId: null,

  traceGraph: {
    nodes: [],
    edges: [],
  },
  selectedNodeData: null,

  messages: [
    { role: 'model', text: 'XAI Дашборд ініціалізовано. Опишіть задачу для аналізу.' }
  ],

  // File System State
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
    } catch (e) {
      console.error("Failed to fetch file", e);
    }
  },

  createNewAnalysis: () => {
    const { pollIntervalId } = get();
    if (pollIntervalId) clearInterval(pollIntervalId);

    const newId = `analysis-${Date.now().toString(36)}`;
    const newAnalysis = {
      id: newId,
      name: `Аналіз #${get().analyses.length + 1}`,
      timestamp: new Date().toISOString()
    };

    set({
      analyses: [...get().analyses, newAnalysis],
      activeAnalysisId: newId,
      executionStatus: 'idle',
      traceGraph: { nodes: [], edges: [] },
      selectedNodeData: null,
      messages: [{ role: 'model', text: 'Нову сесію створено. Очікую ваш запит у чаті.' }],
      isThinking: false,
      pollIntervalId: null
    });
  },

  onNodesChange: (changes) => {
    set((state) => ({
      traceGraph: {
        ...state.traceGraph,
        nodes: applyNodeChanges(changes, state.traceGraph.nodes)
      }
    }))
  },
  onEdgesChange: (changes) => {
    set((state) => ({
      traceGraph: {
        ...state.traceGraph,
        edges: applyEdgeChanges(changes, state.traceGraph.edges)
      }
    }))
  },
  setSelectedNode: (nodeId) => {
    const node = get().traceGraph.nodes.find(n => n.id === nodeId);
    if (node) {
      set({ selectedNodeData: node.data.meta || null });
    }
  },

  sendMessage: async (text) => {
    if (!get().activeAnalysisId) {
      get().createNewAnalysis();
    }

    // Зберігаємо історію до додавання нового повідомлення
    const currentMessages = get().messages;
    const history = currentMessages.map(m => ({ role: m.role, text: m.text }));

    set((state) => ({ 
      messages: [...state.messages, { role: 'user', text }],
      executionStatus: 'processing',
      isThinking: true,
      traceGraph: { nodes: [], edges: [] }
    }));

    try {
      const { activeFilePath, fileContent } = get();
      // Передаємо history 4-м аргументом!
      const response = await CopilotAPI.chat(text, activeFilePath || "", fileContent, history);
      set((state) => ({
        messages: [...state.messages, { role: 'model', text: response.text || response }],
        isThinking: false
      }))
      
      // Симуляція відображення графу після відповіді (або за логікою воркера)
      if (response.includes("ACTION_TRIGGER_EXECUTION")) {
         // Тут зазвичай починається моніторинг Kafka, але для UI-тесту викличемо рендер
         setTimeout(() => get().renderYamlTrace([]), 1000);
      }
    } catch (e) {
      set((state) => ({
        messages: [...state.messages, { role: 'model', text: 'Помилка з\'єднання з сервером Copilot.' }],
        isThinking: false
      }))
    }
  },

  renderYamlTrace: (kafkaLogs) => {
    const mockYamlStructure = `
name: xai_standard_trace
nodes:
  - id: node_orchestrator
    type: ORCHESTRATOR
    status: completed
    meta:
      role: "ORCHESTRATOR"
      model: "llama-3.3-70b-versatile"
      tokens_used: 1240
      execution_time: "1.8s"
      reasoning: "Розбив запит користувача на 2 паралельні задачі: пошук даних і валідація формату."
      summary: "Запит декомпозовано на 3 підзадачі. Визначено маршрут виконання."
      logs: [" [INFO] Аналіз промпту", " [INFO] Побудова плану", " [SUCCESS] Маршрутизацію завершено"]
      
  - id: node_executor
    type: EXECUTOR
    status: completed
    meta:
      role: "EXECUTOR"
      model: "python_executor"
      tokens_used: 850
      execution_time: "2.5s"
      reasoning: "Звернувся до DuckDuckGo API для збору актуальної статистики по запиту."
      summary: "Виконано пошук у системних файлах та зовнішніх API. Отримано сирі дані."
      logs: [" [ACTION] Виклик web_search", " [ACTION] Читання логів", " [SUCCESS] Дані отримано"]

  - id: node_validator
    type: VALIDATOR
    status: failed
    meta:
      role: "VALIDATOR"
      model: "llama-guard-8b"
      tokens_used: 310
      execution_time: "0.5s"
      reasoning: "Перевірка зібраних даних виявила підозрілу аномалію: джерело не є достовірним."
      summary: "ВИЯВЛЕНО ГАЛЮЦИНАЦІЮ: Модель намагалася використати неіснуючий метод API."
      logs: [" [CHECK] Валідація JSON", " [ERROR] Неспівпадіння схеми", " [ALERT] Запит на перезапуск"]

  - id: node_synthesizer
    type: SYNTHESIZER
    status: processing
    meta:
      role: "SYNTHESIZER"
      model: "gemini-2.5-flash"
      tokens_used: 0
      execution_time: "pending"
      reasoning: "Очікую резолюції від валідатора для формування фінального віджета."
      summary: "В процесі очікування..."
      logs: [" [INFO] Очікування даних від EXECUTOR та VALIDATOR"]

edges:
  - source: node_orchestrator
    target: node_executor
    data:
      payload_type: "JSON Task"
      size: "1.2 KB"
      content: '{"task": "search_stats", "query": "latest market trends"}'
  - source: node_executor
    target: node_validator
    data:
      payload_type: "Raw Array"
      size: "8.4 KB"
      content: '[{"source": "unknown.com", "data": 404}]'
  - source: node_validator
    target: node_synthesizer
    data:
      payload_type: "Validation Signal"
      size: "120 B"
      content: '{"status": "HALT", "reason": "hallucination_detected"}'
`;

    try {
      const data = yaml.load(mockYamlStructure);

      const parsedNodes = data.nodes.map((n, idx) => ({
        id: n.id,
        type: 'universal',
        position: { x: 250, y: idx * 180 + 50 },
        data: {
          label: n.id,
          status: n.status,
          meta: n.meta
        }
      }));

      const parsedEdges = data.edges.map((e, idx) => ({
        id: `e-${idx}`,
        source: e.source,
        target: e.target,
        animated: true,
        data: e.data,
        style: {
          stroke: e.source === 'node_validator' ? '#ef4444' : '#10b981',
          strokeWidth: 2
        }
      }));

      set({
        traceGraph: {
          nodes: parsedNodes,
          edges: parsedEdges,
        },
        executionStatus: 'completed',
        isThinking: false,
        messages: [...get().messages, { role: 'model', text: 'Аналіз завершено згідно з архітектурою XAI. Знайдено критичне зауваження у валідаторі. Натисніть на ноду або зв\'язок для деталей.' }]
      });

    } catch (e) {
      console.error("Помилка парсингу XAI маніфесту:", e);
    }
  }
}));

export default useStore;
