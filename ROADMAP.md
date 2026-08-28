# 🗺 NEXUS IDE — Дорожня карта розвитку (Roadmap)

Цей документ визначає актуальний стан виконання та пріоритетні фази розвитку платформи **NEXUS IDE** — візуальної платформи оркестрації мультиагентних пайплайнів на базі концепції "Зоопарку моделей".

---

## 📍 Фази розвитку та статус виконання

```text
  Phase 1: Foundation & Consensus (75% Ready)  ──►  Phase 2: Visual Studio & Least Privilege (70% Ready)
                           │                                                 │
                           ▼                                                 ▼
  Phase 4: Dynamic Widget & Release (50% Ready) ◄──  Phase 3: Execution & Self-Healing (70% Ready)
```

---

### 🟢 Фаза 1: Ядро "Зоопарку моделей" та Консиліум (Consensus Engine)
- [x] **[Базовий ReAct цикл]** Автономний агент із викликом інструментів (`engine/react_loop.py`).
- [x] **[Системні інструменти]** Базові інструменти `file_system`, `http_request`, `python_executor`, `web_search` (`tools/`).
- [x] **[Векторна пам'ять]** Збереження результатів нод у Qdrant (`vector_db/memory.py`).
- [x] **[TASK-04]** Шар безпеки Guardrails через `meta-llama/llama-prompt-guard-2-86m` (`backend/main.py`).
- [x] **[TASK-03]** Консенсусний синтезатор думок та компілятор нод (`engine/consensus.py`, `engine/graph_compiler.py`).
- [~] **[TASK-01]** Асинхронний мульти-LLM диспетчер паралельного штурму (працює на Groq API, заплановано multi-provider fallback).
- [~] **[TASK-02]** Структуровані Pydantic-схеми планів DAG (`backend/models.py`).

---

### 🟡 Фаза 2: Візуальна No-Code студія та Динамічні скіли
- [x] **[TASK-09]** Семантичний каталог інструментів у Qdrant (`vector_db/tool_registry.py`).
- [x] **[TASK-11]** Генератор кастомних Python-інструментів на льоту з Self-Correction retry loop (`engine/tool_generator.py`).
- [x] **[React Flow Canvas]** Кастомні ноди (`MainNode`, `ActionNode`, `SummaryNode`, `CriticNode`, `UniversalAgentNode`).
- [x] **[Інспектор нод]** Перегляд логів, дій та шини даних у сайдбарі (`src/components/layout/Sidebar.jsx`).
- [~] **[TASK-06]** Інтерактивне ручне з'єднання нод (connect handles) та збереження зв'язків у YAML.
- [~] **[TASK-10]** Least-Privilege фільтрація підмножини інструментів для конкретної ноди.
- [ ] **[TASK-05]** Live-екран консиліуму ("Зоопарк моделей думає...").
- [ ] **[TASK-07]** Селектор моделей per-node перед запуском.

---

### 🟠 Фаза 3: Розподілена інфраструктура та Self-Healing
- [x] **[TASK-12]** Kafka-топіки та асинхронна шина подій (`nexus_tasks`, `nexus_results`, `nexus_events`, `agent-steps`).
- [x] **[TASK-14]** Real-time SSE стрімінг оновлень стану у фронтенд (`/api/v1/stream/{job_id}`).
- [x] **[TASK-15]** Внутрішньонодовий "Міні-оркестратор" із перевіркою Критиком та стисканням контексту (`engine/react_loop.py`).
- [x] **[Docker Compose]** Контейнеризація всього стеку (Kafka, Qdrant, Backend, Worker, Frontend).
- [~] **[TASK-13]** Паралельне виконання незалежних гілок графа (потрібен бар'єр синхронізації).
- [~] **[TASK-16]** Динамічна перебудова графа Головним Оркестратором під час виконання при глухому куті.

---

### 🟣 Фаза 4: Фінальний результат (UI-віджети) та Реліз
- [x] **[TASK-19]** Експорт автономного віджета (`api_key`, `iframe_code`, `widget_script` через `/api/v1/agents/{id}/deploy`).
- [~] **[TASK-17]** Специфікація фінальної аналітичної ноди для генерації UI-схеми віджета.
- [ ] **[TASK-18]** Динамічний рендерер віджетів у фронтенді (дашборди, фільтровані таблиці, графіки).
- [ ] Автоматизований деплой у Kubernetes (`k8s/`).

---

Детальний опис кожного завдання, технічні вимоги та критерії прийомки дивіться у [TASKS.md](./TASKS.md).
