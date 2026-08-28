# ⚡ NEXUS IDE: Autonomous Multi-Agent Flow Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![React 18](https://img.shields.io/badge/react-18.x-61dafb.svg)](https://reactjs.org/)
[![Kafka](https://img.shields.io/badge/Kafka-3.7-231f20.svg)](https://kafka.apache.org/)
[![Qdrant](https://img.shields.io/badge/Qdrant-Vector_DB-dc2626.svg)](https://qdrant.tech/)

> **NEXUS IDE** — це платформа нового покоління для візуального проектування, оркестрації та виконання складних мультиагентних LLM-пайплайнів. Замість статичних дерев та суб'єктивної логіки однієї моделі, NEXUS впроваджує **"Зоопарк моделей" (Consilium of LLMs)**, де кілька незалежних нейромереж паралельно штурмують задачу, а Головний Оркестратор синтезує оптимізований граф виконання.

---

## 🌟 Ключові Архітектурні Принципи

1. 🏛 **"Зоопарк моделей" (Consilium of LLMs):** Користувацький промпт паралельно аналізується пулом моделей (`Llama 3.3 70B`, `Qwen 2.5 Coder`, `DeepSeek-V3`, `Gemini 2.5`). Моделі пропонують свої шляхи вирішення, усуваючи bias та галюцинації.
2. 🧠 **Синтез та валідація графа:** Головний Оркестратор об'єднує пропозиції у єдиний DAG-граф. Користувач бачить його у No-Code студії, може змінити моделі per-node або підкоригувати кроки перед натисканням "Старт".
3. 🧰 **Least-Privilege підключення інструментів (Vector DB):** Інструменти (пошук, виконання Python, робота з ФС, HTTP) зберігаються у векторній базі Qdrant. Кожна нода отримує ТІЛЬКИ ті інструменти, які необхідні для її підзадачі.
4. ⚡ **Паралельне виконання (Kafka + Docker):** Ноди графа виконуються паралельно в ізольованих Docker-пісочницях, обмінюючись даними через черги Kafka (`nexus_tasks`, `nexus_results`).
5. 🛡 **Дворівневий Self-Healing:** Внутрішньонодовий "міні-оркестратор" виправляє помилки та синтаксис локально. При критичному збої Головний Оркестратор динамічно перебудовує граф.
6. 📊 **Генерація інтерактивних UI-віджетів:** На виході користувач отримує не просто текст, а згенерований інтерактивний інтерфейс (дашборд, фільтровану таблицю, графіки, чат).

---

## 🏗 Структура Репозиторію

```text
nexus/
├── backend/                  # FastAPI сервер, Kafka продюсер, моделі даних
│   ├── Dockerfile            # Dockerfile для запуску оркестратора
│   ├── main.py               # REST API та SSE ендпоінти
│   ├── models.py             # Pydantic моделі та схеми DAG
│   ├── kafka_producer.py     # Асинхронний стрімінг подій
│   └── workspace/            # Пайплайни та тестові схеми
│
├── engine/                   # Ядро мультиагентної оркестрації
│   ├── consensus.py          # Модуль консиліуму та арбітражу моделей
│   ├── dag_orchestrator.py   # Менеджер фаз та топології графа
│   ├── graph_compiler.py     # Класифікація дій та компіляція нод
│   ├── react_loop.py         # ReAct цикл автономного агента
│   ├── copilot.py            # AI-асистент та планувальник
│   ├── orchestrator.py       # NexusOrchestrator з чергами Kafka
│   └── tool_generator.py     # Динамічна генерація Python-інструментів
│
├── tools/                    # Базові системні інструменти агента
│   ├── base_tool.py          # Інтерфейс інструменту та OpenAI/Groq схеми
│   ├── file_system.py        # Безпечні файлові операції у ./workspace
│   ├── http_request.py       # Виконання HTTP/REST запитів
│   ├── python_executor.py    # Пісочниця для виконання згенерованого коду
│   └── web_search.py         # Інструмент веб-пошуку
│
├── vector_db/                # Векторна пам'ять та реєстр скілів (RAG)
│   ├── memory.py             # Збереження контексту та результатів у Qdrant
│   └── tool_registry.py      # Семантичний пошук потрібних інструментів
│
├── src/                      # Фронтенд (React 18 + Vite + Tailwind CSS + React Flow)
│   ├── components/
│   │   ├── editor/           # Monaco Editor для YAML/коду
│   │   ├── flow/             # React Flow полотно та кастомні ноди
│   │   │   ├── nodes/        # MainNode, ActionNode, SummaryNode, CriticNode
│   │   │   └── FlowCanvas.jsx# Інтерактивне полотно графа
│   │   └── layout/           # Sidebar, CopilotPanel, TopTabs, ProjectDashboard
│   ├── store/useStore.js     # Zustand глобальний стан
│   └── index.css             # Glassmorphism стилі та анімації
│
├── k8s/                      # Kubernetes маніфести деплою
├── docker-compose.yml        # Мульти-контейнерне середовище (Kafka, Qdrant, UI, Backend)
├── nginx.conf                # Nginx проксі з підтримкою /api/ та SSE
├── TASKS.md                  # Повний інженерний беклог за епіками
├── ROADMAP.md                # Дорожня карта розробки
└── NEXUS_ARCHITECTURE_v3.md  # Детальна архітектурна специфікація v3
```

---

## 🚀 Швидкий Старт (Quick Start)

### 1. Передумови (Prerequisites)
- **Docker & Docker Compose** (рекомендовано)
- **Python 3.11+**
- **Node.js 18+ & npm**

### 2. Налаштування оточення
Створіть файл `.env` на основі `.env.example`:
```bash
cp .env.example .env
```
Заповніть ваші ключі API:
```env
GROQ_API_KEY=gsk_...
GEMINI_API_KEY=...
QDRANT_HOST=localhost
QDRANT_PORT=6333
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

### 3. Запуск через Docker Compose (Повний стек)
```bash
docker-compose up --build -d
```
Сервіси будуть доступні за адресами:
* 🌐 **NEXUS Studio (Frontend):** [http://localhost](http://localhost) (або [http://localhost:5173](http://localhost:5173))
* ⚙️ **Backend API & Swagger:** [http://localhost:8000/docs](http://localhost:8000/docs)
* 🧠 **Qdrant Dashboard:** [http://localhost:6333/dashboard](http://localhost:6333/dashboard)

### 4. Локальний запуск для розробки (Dev Mode)

**Бекенд та Воркер:**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Запуск API
uvicorn backend.main:app --reload --port 8000

# В окремому терміналі — запуск Worker Node
python main.py
```

**Фронтенд:**
```bash
npm install
npm run dev
```

---

## 📋 Документація та Беклог

* 📌 **[TASKS.md](./TASKS.md)** — деталізований список завдань з критеріями прийомки (DoD) за всіма 6 архітектурними епіками.
* 🗺 **[ROADMAP.md](./ROADMAP.md)** — дорожня карта та фази розробки.
* 🧠 **[NEXUS_ARCHITECTURE_v3.md](./NEXUS_ARCHITECTURE_v3.md)** — глибокий технічний опис архітектури v3.
* 📐 **[architecture.md](./architecture.md)** — концептуальний опис ролей та життєвого циклу агентів.

---

## 👥 Команда та Workflow

1. Всі нові фічі розробляються у відповідних гілках `feature/<назва-фічі>` та посилаються на завдання з `TASKS.md`.
2. Експериментальні скрипти та згенеровані інструменти розміщуються у `workspace/custom_tools/`.
3. Перед відкриттям Pull Request перевірте компіляцію Python та збірку фронтенду.