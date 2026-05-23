# Context for LLM

### Project Structure:
```text
./
    README.md
    GEMINI.md
    final_architecture.md
    index.html
    postcss.config.js
    tailwind.config.js
    vite.config.js
    docker-compose.yml
    package.json
    package-lock.json
    main.py
    NEXUS_ARCHITECTURE_v3.md
    tools/
        base_tool.py
        file_system.py
        http_request.py
        python_executor.py
        web_search.py
    vector_db/
        memory.py
        tool_registry.py
    engine/
        tool_generator.py
        consensus.py
        copilot.py
        dag_orchestrator.py
        graph_compiler.py
        react_loop.py
    workspace/
        custom_tools/
            custom_tool_v0.py
            google_search_agent.py
            google_search_agent_v0.py
            http_request_sender_v0.py
            search_agent.py
            search_agent_v0.py
            google_curl_agent_v0.py
            агент_для_пошуку_v_gugli_v0.py
            агент_для_гугл_пошуку_v0.py
            агент_для_гугла_v0.py
    backend/
        logger.py
        kafka_producer.py
        models.py
        main.py
        configs/
        workspace/
            ьущц/
        static/
            widget.js
    k8s/
        frontend-deployment.yaml
        frontend-service.yaml
    src/
        index.css
        main.jsx
        App.jsx
        api/
            client.js
            services.js
        components/
            flow/
                FlowCanvas.jsx
                nodes/
                    CriticNode.jsx
                    MainNode.jsx
                    SummaryNode.jsx
                    UniversalAgentNode.jsx
            layout/
                Sidebar.jsx
                CopilotPanel.jsx
                ConfigPanel.jsx
                ProjectDashboard.jsx
        store/
            useStore.js
    logs/
```

### File Contents:

**File: `README.md`**
```markdown
# ai-test

AI CI/CD Pipeline
```

**File: `GEMINI.md`**
```markdown
# SYSTEM INSTRUCTION FOR CLI AGENT: NEXUS IDE FRONTEND BUILD

## 1. Role & Objective
You are an Expert Frontend Engineer and React Architect. Your objective is to build the "NEXUS IDE", a Web IDE for visual AI agent orchestration.
You must transition a static HTML/Tailwind prototype into a production-ready React 18 application (using Vite) while strictly adhering to the provided architecture and node schemas.

## 2. Context Files to Ingest
Before writing any code, you MUST read and analyze the following files in the repository:
1. `design.html` - Contains the exact DOM structure, Tailwind classes, glassmorphism CSS, and layout logic. Your React components MUST look exactly like this.
2. `FROM.md` (Frontend Architecture Spec) - Defines the component tree, Zustand state management, bidirectional YAML<->Graph sync logic, and REST API payloads.
3. `NODE_BLOKS.md` - Defines the strict schema for the nodes that need to be parsed from YAML into the React Flow graph.

## 3. Technology Stack Requirements
* **Build Tool:** Vite (React + TypeScript/JavaScript)
* **Styling:** Tailwind CSS (extract custom styles from `design.html` into `index.css`)
* **Dependencies to Install:** * `@monaco-editor/react` (Code Editor)
  * `reactflow` (Node Graph)
  * `zustand` (State Management)
  * `js-yaml` (Data Parsing)
  * `lucide-react` (Icons)
  * `clsx`, `tailwind-merge` (Class manipulation)

## 4. Execution Plan (Follow Strictly)

### Phase 1: Initialization & Layout
1. Initialize a Vite React project in the current directory (do not overwrite `.venv`).
2. Install the required dependencies.
3. Extract the custom CSS from `<style>` in `design.html` and place it in the global stylesheet.
4. Break down `design.html` into layout components: `Sidebar`, `TopTabs`, `CopilotPanel`. Assemble them in `App.jsx`.

### Phase 2: State Management (Zustand)
1. Create `store.js` using Zustand.
2. Implement the state exactly as defined in `FROM.md` (activeTab, activeFilePath, fileContent, nodes, edges).

### Phase 3: Monaco Editor Integration
1. Create `MonacoWrapper.jsx` to replace the static `<pre>` code block from `design.html`.
2. Bind the editor's value to the Zustand store (`fileContent`).

### Phase 4: React Flow & Custom Nodes
1. Create custom React Flow node components (`MainNode.jsx`, `SummaryNode.jsx`, `CriticNode.jsx`).
2. Apply the exact CSS classes and structure from the `.node-block` elements in `design.html` to these React components.
3. Set up the `FlowCanvas.jsx` to render the nodes and edges from the Zustand store.

### Phase 5: The YAML Bridge
1. Implement the `js-yaml` parsing logic to convert the `agent_flow.yaml` schema (from `NODE_BLOKS.md`) into React Flow nodes/edges.
2. Ensure bidirectional synchronization.

## 5. Strict Constraints
* **NO DESIGN DEVIATION:** The final React app must look 100% identical to `design.html`. Keep the `#0A0A0E` background, glassmorphism panels (`bg-white/[0.02]`), and glowing node borders.
* **MODULARITY:** Do not dump everything into `App.jsx`. Follow the component tree defined in `FROM.md`.
* **MOCK API FIRST:** For now, mock the REST API calls (`fetch` wrappers) returning dummy data to ensure the UI is functional.

Execute Phase 1 to Phase 5 sequentially. Confirm completion of each phase.
```

**File: `final_architecture.md`**
```markdown
# 🧠 Архітектурна Концепція: NEXUS AGENT (The Agent Factory)

## 1. Візія та Головна Концепція
Сьогодні ринок пропонує створювати ботів через ручний Drag-and-Drop. Наша концепція — **AI, що створює AI (Agent Factory)**. 

**NEXUS AGENT** — це не просто конструктор. Це потужний "Мета-Оркестратор", який спілкується з користувачем, розуміє бізнес-задачу і **самостійно плодить, програмує та налаштовує спеціалізованих міні-агентів** усередині ізольованих пісочниць. Граф на фронтенді — це не інструмент збірки, це *візуалізатор свідомості* та інтерфейс для ітеративного покращення.

---

## 2. Ключові Архітектурні Принципи (Execution Engine)

### 📐 Принцип 1: Triangulation (Консиліум Експертів)
Для уникнення галюцинацій та забезпечення accountability (відповідальності), критичні логічні рішення не приймаються однією моделлю. 
Ми паралельно запускаємо запит у **"Зоопарк моделей"** на базі Groq (напр., `llama-3.3-70b-versatile`, `qwen/qwen3-32b`, `gpt-oss-120b`). Моделі "штурмують" задачу, а окремий AI-суддя формує єдиний, найбільш об'єктивний план.

### 🗜 Принцип 2: Context Compression ("Не засирай контекст")
Агенти не тягнуть за собою всю історію виконання (напр., 100 викликів curl чи довгі логи). Робочий цикл кожної групи міні-агентів жорстко регламентований:
1. **Завдання** (що зробити).
2. **Консиліум / Дія** (виконання Tool Call).
3. **Верифікація** (окремий агент перевіряє результат на помилки).
4. **Summary** (Підсумок кроку).
У наступну ітерацію передається *тільки* короткий Summary та нове завдання. Це економить токени і утримує фокус LLM.

### 🛡 Принцип 3: Dynamic Sandboxing (Пісочниці)
Створений міні-агент виконується в окремому середовищі. Мета-Оркестратор не просто дає йому базові тулзи (веб-пошук), він **пише для нього кастомні інструменти** (Python-скрипти) під конкретну задачу і наділяє їх специфічними Guardrails (напр., `llama-prompt-guard-2-86m`).

---

## 3. UI/UX: Граф як "Дзеркало Свідомості"

Граф (Node Canvas) будується **після або під час** виконання, а не до нього.
Мета-Оркестратор класифікує сотні мікро-дій міні-агента у логічні блоки (Ноди / Шини даних).
* *Приклад:* Якщо агент 50 разів звернувся до API магазину, користувач бачить одну ноду "Збір даних продажів".
* Клікнувши на ноду, користувач бачить розгорнутий лог дій.
* **Міні-Оркестратор (Чат):** Якщо користувача щось не влаштовує, він пише в чат. Чат аналізує фідбек: якщо це дрібниця (змінити тон тексту) — він править системний промпт сам. Якщо проблема глобальна (змінити джерело даних) — він повертає задачу Мета-Оркестратору на повну ітерацію переробки.

---

## 4. Життєвий Цикл Створення Агента (Стратегія Demo & Release)

Щоб продемонструвати можливості платформи (Deploy Anywhere), процес розробки розбито на ітерації. Саме так система буде презентована на фінальному пітчі:

### 🟢 Stage 1: ALPHA (За 60 секунд)
* **Дія:** Користувач (через чат) вставляє сире ТЗ. Мета-Оркестратор задає 1-2 уточнюючих питання і миттєво генерує "Альфа-агента".
* **Суть:** Агент збирається з базових наявних скілів. 
* **Результат:** Користувач отримує віджет/API для Assisted-тестування. Він бачить, що агент працює, але логіка ще поверхнева.

### 🟡 Stage 2: BETA (Custom Engineering)
* **Дія:** Користувач дає фідбек: "Зроби аналіз глибшим, напиши парсер для конкретного сайту". 
* **Суть:** Мета-Оркестратор розуміє, що стандартних скілів не вистачає. Він **фізично генерує новий Python-код (Custom Tool)**, компілює його і впроваджує в ізольовану пам'ять Бета-агента.
* **Результат:** Агент отримує "адаптовані скіли", яких не було в системі 5 хвилин тому.

### 🚀 Stage 3: FINAL RELEASE (Deploy Anywhere)
* **Дія:** Після ітерацій верифікації (коли "Консиліум" і користувач задоволені), Мета-Оркестратор фіксує стан.
* **Суть:** Воркфлоу пакується у фінальний JSON/YAML маніфест. Надається стабільний REST API ключ або JS-віджет (iframe).
* **Результат:** Створений Агент працює на зовнішньому сайті (напр., в іншому вікні браузера), повністю незалежно від нашої IDE.

---

## 5. Технічна Реалізація (Under the Hood)
* **Шина Даних:** `Kafka` (KRaft mode) для маршрутизації подій між Оркестратором, Міні-агентами та UI.
* **Векторна База:** `Qdrant` для збереження контексту (Context Compression) та семантичного пошуку згенерованих інструментів.
* **Пайплайн Виконання:** Python (Async) з використанням нативного Tool Calling від Groq.
* **UI:** React Flow (для графа) + Monaco Editor + Zustand.
* **Деплой:** K3s (Kubernetes) для ізоляції згенерованих контейнерів-воркерів (або логічна ізоляція в єдиному pre-warmed контейнері для швидкості демо).11
```

**File: `index.html`**
```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>NEXUS IDE</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>

```

**File: `postcss.config.js`**
```javascript
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}

```

**File: `tailwind.config.js`**
```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        background: '#0A0A0E',
      }
    },
  },
  plugins: [],
}

```

**File: `vite.config.js`**
```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
})

```

**File: `docker-compose.yml`**
```yaml
services:
  qdrant:
    image: qdrant/qdrant:latest
    container_name: qdrant
    ports:
      - "6333:6333"
    volumes:
      - qdrant_storage:/qdrant/storage

  kafka:
    image: apache/kafka:3.7.0
    container_name: kafka
    ports: 
      - "9092:9092"
    environment:
      - KAFKA_NODE_ID=1
      - KAFKA_PROCESS_ROLES=broker,controller
      - KAFKA_LISTENERS=PLAINTEXT://:9092,CONTROLLER://:9093
      - KAFKA_ADVERTISED_LISTENERS=PLAINTEXT://kafka:9092
      - KAFKA_CONTROLLER_QUORUM_VOTERS=1@kafka:9093
      - KAFKA_CONTROLLER_LISTENER_NAMES=CONTROLLER
      - KAFKA_LISTENER_SECURITY_PROTOCOL_MAP=PLAINTEXT:PLAINTEXT,CONTROLLER:PLAINTEXT
      - KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR=1
      - KAFKA_GROUP_INITIAL_REBALANCE_DELAY_MS=0
      - KAFKA_TRANSACTION_STATE_LOG_REPLICATION_FACTOR=1
      - KAFKA_TRANSACTION_STATE_LOG_MIN_ISR=1
    healthcheck:
      test: ["CMD", "/opt/kafka/bin/kafka-topics.sh", "--bootstrap-server", "localhost:9092", "--list"]
      interval: 10s
      timeout: 5s
      retries: 5

  orchestrator-backend:
    build:
      context: .
      dockerfile: Dockerfile.backend
    container_name: orchestrator-backend
    ports:
      - "8000:8000"
    depends_on:
      kafka:
        condition: service_healthy
    environment:
      - KAFKA_BOOTSTRAP_SERVERS=kafka:9092
    volumes:
      - .:/app

  agent-worker:
    build:
      context: .
      dockerfile: Dockerfile.worker
    container_name: agent-worker
    depends_on:
      kafka:
        condition: service_healthy
      qdrant:
        condition: service_started
    env_file:
      - .env
    environment:
      - KAFKA_BOOTSTRAP_SERVERS=kafka:9092
      - QDRANT_HOST=qdrant
      - QDRANT_PORT=6333
    volumes:
      - .:/app

  nexus-frontend:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: nexus-frontend
    ports:
      - "80:80"
    depends_on:
      - orchestrator-backend

volumes:
  qdrant_storage:

```

**File: `package.json`**
```json
{
  "name": "nexus-ide",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "lint": "eslint .",
    "preview": "vite preview"
  },
  "dependencies": {
    "@monaco-editor/react": "^4.6.0",
    "axios": "^1.16.1",
    "clsx": "^2.1.1",
    "dompurify": "^3.4.5",
    "js-yaml": "^4.1.0",
    "lucide-react": "^0.453.0",
    "marked": "^18.0.4",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "reactflow": "^11.11.4",
    "tailwind-merge": "^2.5.4",
    "zustand": "^4.5.5"
  },
  "devDependencies": {
    "@types/react": "^18.3.12",
    "@types/react-dom": "^18.3.1",
    "@vitejs/plugin-react": "^4.3.3",
    "autoprefixer": "^10.4.20",
    "postcss": "^8.4.47",
    "tailwindcss": "^3.4.14",
    "vite": "^5.4.10"
  }
}

```

**File: `package-lock.json`**
```json
{
  "name": "nexus-ide",
  "version": "0.0.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "nexus-ide",
      "version": "0.0.0",
      "dependencies": {
        "@monaco-editor/react": "^4.6.0",
        "axios": "^1.16.1",
        "clsx": "^2.1.1",
        "dompurify": "^3.4.5",
        "js-yaml": "^4.1.0",
        "lucide-react": "^0.453.0",
        "marked": "^18.0.4",
        "react": "^18.3.1",
        "react-dom": "^18.3.1",
        "reactflow": "^11.11.4",
        "tailwind-merge": "^2.5.4",
        "zustand": "^4.5.5"
      },
      "devDependencies": {
        "@types/react": "^18.3.12",
        "@types/react-dom": "^18.3.1",
        "@vitejs/plugin-react": "^4.3.3",
        "autoprefixer": "^10.4.20",
        "postcss": "^8.4.47",
        "tailwindcss": "^3.4.14",
        "vite": "^5.4.10"
      }
    },
    "node_modules/@alloc/quick-lru": {
      "version": "5.2.0",
      "resolved": "https://registry.npmjs.org/@alloc/quick-lru/-/quick-lru-5.2.0.tgz",
      "integrity": "sha512-UrcABB+4bUrFABwbluTIBErXwvbsU/V7TZWfmbgJfbkwiBuziS9gxdODUyuiecfdGQ85jglMW6juS3+z5TsKLw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=10"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/@babel/code-frame": {
      "version": "7.29.0",
      "resolved": "https://registry.npmjs.org/@babel/code-frame/-/code-frame-7.29.0.tgz",
      "integrity": "sha512-9NhCeYjq9+3uxgdtp20LSiJXJvN0FeCtNGpJxuMFZ1Kv3cWUNb6DOhJwUvcVCzKGR66cw4njwM6hrJLqgOwbcw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-validator-identifier": "^7.28.5",
        "js-tokens": "^4.0.0",
        "picocolors": "^1.1.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/compat-data": {
      "version": "7.29.3",
      "resolved": "https://registry.npmjs.org/@babel/compat-data/-/compat-data-7.29.3.tgz",
      "integrity": "sha512-LIVqM46zQWZhj17qA8wb4nW/ixr2y1Nw+r1etiAWgRM6U1IqP+LNhL1yg440jYZR72jCWcWbLWzIosH+uP1fqg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/core": {
      "version": "7.29.0",
      "resolved": "https://registry.npmjs.org/@babel/core/-/core-7.29.0.tgz",
      "integrity": "sha512-CGOfOJqWjg2qW/Mb6zNsDm+u5vFQ8DxXfbM09z69p5Z6+mE1ikP2jUXw+j42Pf1XTYED2Rni5f95npYeuwMDQA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.29.0",
        "@babel/generator": "^7.29.0",
        "@babel/helper-compilation-targets": "^7.28.6",
        "@babel/helper-module-transforms": "^7.28.6",
        "@babel/helpers": "^7.28.6",
        "@babel/parser": "^7.29.0",
        "@babel/template": "^7.28.6",
        "@babel/traverse": "^7.29.0",
        "@babel/types": "^7.29.0",
        "@jridgewell/remapping": "^2.3.5",
        "convert-source-map": "^2.0.0",
        "debug": "^4.1.0",
        "gensync": "^1.0.0-beta.2",
        "json5": "^2.2.3",
        "semver": "^6.3.1"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "funding": {
        "type": "opencollective",
        "url": "https://opencollective.com/babel"
      }
    },
    "node_modules/@babel/generator": {
      "version": "7.29.1",
      "resolved": "https://registry.npmjs.org/@babel/generator/-/generator-7.29.1.tgz",
      "integrity": "sha512-qsaF+9Qcm2Qv8SRIMMscAvG4O3lJ0F1GuMo5HR/Bp02LopNgnZBC/EkbevHFeGs4ls/oPz9v+Bsmzbkbe+0dUw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/parser": "^7.29.0",
        "@babel/types": "^7.29.0",
        "@jridgewell/gen-mapping": "^0.3.12",
        "@jridgewell/trace-mapping": "^0.3.28",
        "jsesc": "^3.0.2"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-compilation-targets": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/helper-compilation-targets/-/helper-compilation-targets-7.28.6.tgz",
      "integrity": "sha512-JYtls3hqi15fcx5GaSNL7SCTJ2MNmjrkHXg4FSpOA/grxK8KwyZ5bubHsCq8FXCkua6xhuaaBit+3b7+VZRfcA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/compat-data": "^7.28.6",
        "@babel/helper-validator-option": "^7.27.1",
        "browserslist": "^4.24.0",
        "lru-cache": "^5.1.1",
        "semver": "^6.3.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-globals": {
      "version": "7.28.0",
      "resolved": "https://registry.npmjs.org/@babel/helper-globals/-/helper-globals-7.28.0.tgz",
      "integrity": "sha512-+W6cISkXFa1jXsDEdYA8HeevQT/FULhxzR99pxphltZcVaugps53THCeiWA8SguxxpSp3gKPiuYfSWopkLQ4hw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-module-imports": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/helper-module-imports/-/helper-module-imports-7.28.6.tgz",
      "integrity": "sha512-l5XkZK7r7wa9LucGw9LwZyyCUscb4x37JWTPz7swwFE/0FMQAGpiWUZn8u9DzkSBWEcK25jmvubfpw2dnAMdbw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/traverse": "^7.28.6",
        "@babel/types": "^7.28.6"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-module-transforms": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/helper-module-transforms/-/helper-module-transforms-7.28.6.tgz",
      "integrity": "sha512-67oXFAYr2cDLDVGLXTEABjdBJZ6drElUSI7WKp70NrpyISso3plG9SAGEF6y7zbha/wOzUByWWTJvEDVNIUGcA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-module-imports": "^7.28.6",
        "@babel/helper-validator-identifier": "^7.28.5",
        "@babel/traverse": "^7.28.6"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0"
      }
    },
    "node_modules/@babel/helper-plugin-utils": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/helper-plugin-utils/-/helper-plugin-utils-7.28.6.tgz",
      "integrity": "sha512-S9gzZ/bz83GRysI7gAD4wPT/AI3uCnY+9xn+Mx/KPs2JwHJIz1W8PZkg2cqyt3RNOBM8ejcXhV6y8Og7ly/Dug==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-string-parser": {
      "version": "7.27.1",
      "resolved": "https://registry.npmjs.org/@babel/helper-string-parser/-/helper-string-parser-7.27.1.tgz",
      "integrity": "sha512-qMlSxKbpRlAridDExk92nSobyDdpPijUq2DW6oDnUqd0iOGxmQjyqhMIihI9+zv4LPyZdRje2cavWPbCbWm3eA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-validator-identifier": {
      "version": "7.28.5",
      "resolved": "https://registry.npmjs.org/@babel/helper-validator-identifier/-/helper-validator-identifier-7.28.5.tgz",
      "integrity": "sha512-qSs4ifwzKJSV39ucNjsvc6WVHs6b7S03sOh2OcHF9UHfVPqWWALUsNUVzhSBiItjRZoLHx7nIarVjqKVusUZ1Q==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helper-validator-option": {
      "version": "7.27.1",
      "resolved": "https://registry.npmjs.org/@babel/helper-validator-option/-/helper-validator-option-7.27.1.tgz",
      "integrity": "sha512-YvjJow9FxbhFFKDSuFnVCe2WxXk1zWc22fFePVNEaWJEu8IrZVlda6N0uHwzZrUM1il7NC9Mlp4MaJYbYd9JSg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/helpers": {
      "version": "7.29.2",
      "resolved": "https://registry.npmjs.org/@babel/helpers/-/helpers-7.29.2.tgz",
      "integrity": "sha512-HoGuUs4sCZNezVEKdVcwqmZN8GoHirLUcLaYVNBK2J0DadGtdcqgr3BCbvH8+XUo4NGjNl3VOtSjEKNzqfFgKw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/template": "^7.28.6",
        "@babel/types": "^7.29.0"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/parser": {
      "version": "7.29.3",
      "resolved": "https://registry.npmjs.org/@babel/parser/-/parser-7.29.3.tgz",
      "integrity": "sha512-b3ctpQwp+PROvU/cttc4OYl4MzfJUWy6FZg+PMXfzmt/+39iHVF0sDfqay8TQM3JA2EUOyKcFZt75jWriQijsA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.29.0"
      },
      "bin": {
        "parser": "bin/babel-parser.js"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@babel/plugin-transform-react-jsx-self": {
      "version": "7.27.1",
      "resolved": "https://registry.npmjs.org/@babel/plugin-transform-react-jsx-self/-/plugin-transform-react-jsx-self-7.27.1.tgz",
      "integrity": "sha512-6UzkCs+ejGdZ5mFFC/OCUrv028ab2fp1znZmCZjAOBKiBK2jXD1O+BPSfX8X2qjJ75fZBMSnQn3Rq2mrBJK2mw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-plugin-utils": "^7.27.1"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@babel/plugin-transform-react-jsx-source": {
      "version": "7.27.1",
      "resolved": "https://registry.npmjs.org/@babel/plugin-transform-react-jsx-source/-/plugin-transform-react-jsx-source-7.27.1.tgz",
      "integrity": "sha512-zbwoTsBruTeKB9hSq73ha66iFeJHuaFkUbwvqElnygoNbj/jHRsSeokowZFN3CZ64IvEqcmmkVe89OPXc7ldAw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-plugin-utils": "^7.27.1"
      },
      "engines": {
        "node": ">=6.9.0"
      },
      "peerDependencies": {
        "@babel/core": "^7.0.0-0"
      }
    },
    "node_modules/@babel/template": {
      "version": "7.28.6",
      "resolved": "https://registry.npmjs.org/@babel/template/-/template-7.28.6.tgz",
      "integrity": "sha512-YA6Ma2KsCdGb+WC6UpBVFJGXL58MDA6oyONbjyF/+5sBgxY/dwkhLogbMT2GXXyU84/IhRw/2D1Os1B/giz+BQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.28.6",
        "@babel/parser": "^7.28.6",
        "@babel/types": "^7.28.6"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/traverse": {
      "version": "7.29.0",
      "resolved": "https://registry.npmjs.org/@babel/traverse/-/traverse-7.29.0.tgz",
      "integrity": "sha512-4HPiQr0X7+waHfyXPZpWPfWL/J7dcN1mx9gL6WdQVMbPnF3+ZhSMs8tCxN7oHddJE9fhNE7+lxdnlyemKfJRuA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/code-frame": "^7.29.0",
        "@babel/generator": "^7.29.0",
        "@babel/helper-globals": "^7.28.0",
        "@babel/parser": "^7.29.0",
        "@babel/template": "^7.28.6",
        "@babel/types": "^7.29.0",
        "debug": "^4.3.1"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@babel/types": {
      "version": "7.29.0",
      "resolved": "https://registry.npmjs.org/@babel/types/-/types-7.29.0.tgz",
      "integrity": "sha512-LwdZHpScM4Qz8Xw2iKSzS+cfglZzJGvofQICy7W7v4caru4EaAmyUuO6BGrbyQ2mYV11W0U8j5mBhd14dd3B0A==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/helper-string-parser": "^7.27.1",
        "@babel/helper-validator-identifier": "^7.28.5"
      },
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/@esbuild/aix-ppc64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/aix-ppc64/-/aix-ppc64-0.21.5.tgz",
      "integrity": "sha512-1SDgH6ZSPTlggy1yI6+Dbkiz8xzpHJEVAlF/AM1tHPLsf5STom9rwtjE4hKAF20FfXXNTFqEYXyJNWh1GiZedQ==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "aix"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/android-arm": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm/-/android-arm-0.21.5.tgz",
      "integrity": "sha512-vCPvzSjpPHEi1siZdlvAlsPxXl7WbOVUBBAowWug4rJHb68Ox8KualB+1ocNvT5fjv6wpkX6o/iEpbDrf68zcg==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/android-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/android-arm64/-/android-arm64-0.21.5.tgz",
      "integrity": "sha512-c0uX9VAUBQ7dTDCjq+wdyGLowMdtR/GoC2U5IYk/7D1H1JYC0qseD7+11iMP2mRLN9RcCMRcjC4YMclCzGwS/A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/android-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/android-x64/-/android-x64-0.21.5.tgz",
      "integrity": "sha512-D7aPRUUNHRBwHxzxRvp856rjUHRFW1SdQATKXH2hqA0kAZb1hKmi02OpYRacl0TxIGz/ZmXWlbZgjwWYaCakTA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/darwin-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-arm64/-/darwin-arm64-0.21.5.tgz",
      "integrity": "sha512-DwqXqZyuk5AiWWf3UfLiRDJ5EDd49zg6O9wclZ7kUMv2WRFr4HKjXp/5t8JZ11QbQfUS6/cRCKGwYhtNAY88kQ==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/darwin-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/darwin-x64/-/darwin-x64-0.21.5.tgz",
      "integrity": "sha512-se/JjF8NlmKVG4kNIuyWMV/22ZaerB+qaSi5MdrXtd6R08kvs2qCN4C09miupktDitvh8jRFflwGFBQcxZRjbw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/freebsd-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-arm64/-/freebsd-arm64-0.21.5.tgz",
      "integrity": "sha512-5JcRxxRDUJLX8JXp/wcBCy3pENnCgBR9bN6JsY4OmhfUtIHe3ZW0mawA7+RDAcMLrMIZaf03NlQiX9DGyB8h4g==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/freebsd-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/freebsd-x64/-/freebsd-x64-0.21.5.tgz",
      "integrity": "sha512-J95kNBj1zkbMXtHVH29bBriQygMXqoVQOQYA+ISs0/2l3T9/kj42ow2mpqerRBxDJnmkUDCaQT/dfNXWX/ZZCQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-arm": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm/-/linux-arm-0.21.5.tgz",
      "integrity": "sha512-bPb5AHZtbeNGjCKVZ9UGqGwo8EUu4cLq68E95A53KlxAPRmUyYv2D6F0uUI65XisGOL1hBP5mTronbgo+0bFcA==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-arm64/-/linux-arm64-0.21.5.tgz",
      "integrity": "sha512-ibKvmyYzKsBeX8d8I7MH/TMfWDXBF3db4qM6sy+7re0YXya+K1cem3on9XgdT2EQGMu4hQyZhan7TeQ8XkGp4Q==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-ia32": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ia32/-/linux-ia32-0.21.5.tgz",
      "integrity": "sha512-YvjXDqLRqPDl2dvRODYmmhz4rPeVKYvppfGYKSNGdyZkA01046pLWyRKKI3ax8fbJoK5QbxblURkwK/MWY18Tg==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-loong64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-loong64/-/linux-loong64-0.21.5.tgz",
      "integrity": "sha512-uHf1BmMG8qEvzdrzAqg2SIG/02+4/DHB6a9Kbya0XDvwDEKCoC8ZRWI5JJvNdUjtciBGFQ5PuBlpEOXQj+JQSg==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-mips64el": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-mips64el/-/linux-mips64el-0.21.5.tgz",
      "integrity": "sha512-IajOmO+KJK23bj52dFSNCMsz1QP1DqM6cwLUv3W1QwyxkyIWecfafnI555fvSGqEKwjMXVLokcV5ygHW5b3Jbg==",
      "cpu": [
        "mips64el"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-ppc64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-ppc64/-/linux-ppc64-0.21.5.tgz",
      "integrity": "sha512-1hHV/Z4OEfMwpLO8rp7CvlhBDnjsC3CttJXIhBi+5Aj5r+MBvy4egg7wCbe//hSsT+RvDAG7s81tAvpL2XAE4w==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-riscv64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-riscv64/-/linux-riscv64-0.21.5.tgz",
      "integrity": "sha512-2HdXDMd9GMgTGrPWnJzP2ALSokE/0O5HhTUvWIbD3YdjME8JwvSCnNGBnTThKGEB91OZhzrJ4qIIxk/SBmyDDA==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-s390x": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-s390x/-/linux-s390x-0.21.5.tgz",
      "integrity": "sha512-zus5sxzqBJD3eXxwvjN1yQkRepANgxE9lgOW2qLnmr8ikMTphkjgXu1HR01K4FJg8h1kEEDAqDcZQtbrRnB41A==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/linux-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/linux-x64/-/linux-x64-0.21.5.tgz",
      "integrity": "sha512-1rYdTpyv03iycF1+BhzrzQJCdOuAOtaqHTWJZCWvijKD2N5Xu0TtVC8/+1faWqcP9iBCWOmjmhoH94dH82BxPQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/netbsd-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/netbsd-x64/-/netbsd-x64-0.21.5.tgz",
      "integrity": "sha512-Woi2MXzXjMULccIwMnLciyZH4nCIMpWQAs049KEeMvOcNADVxo0UBIQPfSmxB3CWKedngg7sWZdLvLczpe0tLg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "netbsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/openbsd-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/openbsd-x64/-/openbsd-x64-0.21.5.tgz",
      "integrity": "sha512-HLNNw99xsvx12lFBUwoT8EVCsSvRNDVxNpjZ7bPn947b8gJPzeHWyNVhFsaerc0n3TsbOINvRP2byTZ5LKezow==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/sunos-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/sunos-x64/-/sunos-x64-0.21.5.tgz",
      "integrity": "sha512-6+gjmFpfy0BHU5Tpptkuh8+uw3mnrvgs+dSPQXQOv3ekbordwnzTVEb4qnIvQcYXq6gzkyTnoZ9dZG+D4garKg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "sunos"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/win32-arm64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-arm64/-/win32-arm64-0.21.5.tgz",
      "integrity": "sha512-Z0gOTd75VvXqyq7nsl93zwahcTROgqvuAcYDUr+vOv8uHhNSKROyU961kgtCD1e95IqPKSQKH7tBTslnS3tA8A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/win32-ia32": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-ia32/-/win32-ia32-0.21.5.tgz",
      "integrity": "sha512-SWXFF1CL2RVNMaVs+BBClwtfZSvDgtL//G/smwAc5oVK/UPu2Gu9tIaRgFmYFFKrmg3SyAjSrElf0TiJ1v8fYA==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@esbuild/win32-x64": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/@esbuild/win32-x64/-/win32-x64-0.21.5.tgz",
      "integrity": "sha512-tQd/1efJuzPC6rCFwEvLtci/xNFcTZknmXs98FYDfGE4wP9ClFV98nyKrzJKVPMhdDnjzLhdUyMX4PsQAPjwIw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ],
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/@jridgewell/gen-mapping": {
      "version": "0.3.13",
      "resolved": "https://registry.npmjs.org/@jridgewell/gen-mapping/-/gen-mapping-0.3.13.tgz",
      "integrity": "sha512-2kkt/7niJ6MgEPxF0bYdQ6etZaA+fQvDcLKckhy1yIQOzaoKjBBjSj63/aLVjYE3qhRt5dvM+uUyfCg6UKCBbA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@jridgewell/sourcemap-codec": "^1.5.0",
        "@jridgewell/trace-mapping": "^0.3.24"
      }
    },
    "node_modules/@jridgewell/remapping": {
      "version": "2.3.5",
      "resolved": "https://registry.npmjs.org/@jridgewell/remapping/-/remapping-2.3.5.tgz",
      "integrity": "sha512-LI9u/+laYG4Ds1TDKSJW2YPrIlcVYOwi2fUC6xB43lueCjgxV4lffOCZCtYFiH6TNOX+tQKXx97T4IKHbhyHEQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@jridgewell/gen-mapping": "^0.3.5",
        "@jridgewell/trace-mapping": "^0.3.24"
      }
    },
    "node_modules/@jridgewell/resolve-uri": {
      "version": "3.1.2",
      "resolved": "https://registry.npmjs.org/@jridgewell/resolve-uri/-/resolve-uri-3.1.2.tgz",
      "integrity": "sha512-bRISgCIjP20/tbWSPWMEi54QVPRZExkuD9lJL+UIxUKtwVJA8wW1Trb1jMs1RFXo1CBTNZ/5hpC9QvmKWdopKw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/@jridgewell/sourcemap-codec": {
      "version": "1.5.5",
      "resolved": "https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.5.5.tgz",
      "integrity": "sha512-cYQ9310grqxueWbl+WuIUIaiUaDcj7WOq5fVhEljNVgRfOUhY9fy2zTvfoqWsnebh8Sl70VScFbICvJnLKB0Og==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@jridgewell/trace-mapping": {
      "version": "0.3.31",
      "resolved": "https://registry.npmjs.org/@jridgewell/trace-mapping/-/trace-mapping-0.3.31.tgz",
      "integrity": "sha512-zzNR+SdQSDJzc8joaeP8QQoCQr8NuYx2dIIytl1QeBEZHJ9uW6hebsrYgbz8hJwUQao3TWCMtmfV8Nu1twOLAw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@jridgewell/resolve-uri": "^3.1.0",
        "@jridgewell/sourcemap-codec": "^1.4.14"
      }
    },
    "node_modules/@monaco-editor/loader": {
      "version": "1.7.0",
      "resolved": "https://registry.npmjs.org/@monaco-editor/loader/-/loader-1.7.0.tgz",
      "integrity": "sha512-gIwR1HrJrrx+vfyOhYmCZ0/JcWqG5kbfG7+d3f/C1LXk2EvzAbHSg3MQ5lO2sMlo9izoAZ04shohfKLVT6crVA==",
      "license": "MIT",
      "dependencies": {
        "state-local": "^1.0.6"
      }
    },
    "node_modules/@monaco-editor/react": {
      "version": "4.7.0",
      "resolved": "https://registry.npmjs.org/@monaco-editor/react/-/react-4.7.0.tgz",
      "integrity": "sha512-cyzXQCtO47ydzxpQtCGSQGOC8Gk3ZUeBXFAxD+CWXYFo5OqZyZUonFl0DwUlTyAfRHntBfw2p3w4s9R6oe1eCA==",
      "license": "MIT",
      "dependencies": {
        "@monaco-editor/loader": "^1.5.0"
      },
      "peerDependencies": {
        "monaco-editor": ">= 0.25.0 < 1",
        "react": "^16.8.0 || ^17.0.0 || ^18.0.0 || ^19.0.0",
        "react-dom": "^16.8.0 || ^17.0.0 || ^18.0.0 || ^19.0.0"
      }
    },
    "node_modules/@nodelib/fs.scandir": {
      "version": "2.1.5",
      "resolved": "https://registry.npmjs.org/@nodelib/fs.scandir/-/fs.scandir-2.1.5.tgz",
      "integrity": "sha512-vq24Bq3ym5HEQm2NKCr3yXDwjc7vTsEThRDnkp2DK9p1uqLR+DHurm/NOTo0KG7HYHU7eppKZj3MyqYuMBf62g==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@nodelib/fs.stat": "2.0.5",
        "run-parallel": "^1.1.9"
      },
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/@nodelib/fs.stat": {
      "version": "2.0.5",
      "resolved": "https://registry.npmjs.org/@nodelib/fs.stat/-/fs.stat-2.0.5.tgz",
      "integrity": "sha512-RkhPPp2zrqDAQA/2jNhnztcPAlv64XdhIp7a7454A5ovI7Bukxgt7MX7udwAu3zg1DcpPU0rz3VV1SeaqvY4+A==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/@nodelib/fs.walk": {
      "version": "1.2.8",
      "resolved": "https://registry.npmjs.org/@nodelib/fs.walk/-/fs.walk-1.2.8.tgz",
      "integrity": "sha512-oGB+UxlgWcgQkgwo8GcEGwemoTFt3FIO9ababBmaGwXIoBKZ+GTy0pP185beGg7Llih/NSHSV2XAs1lnznocSg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@nodelib/fs.scandir": "2.1.5",
        "fastq": "^1.6.0"
      },
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/@reactflow/background": {
      "version": "11.3.14",
      "resolved": "https://registry.npmjs.org/@reactflow/background/-/background-11.3.14.tgz",
      "integrity": "sha512-Gewd7blEVT5Lh6jqrvOgd4G6Qk17eGKQfsDXgyRSqM+CTwDqRldG2LsWN4sNeno6sbqVIC2fZ+rAUBFA9ZEUDA==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "classcat": "^5.0.3",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/controls": {
      "version": "11.2.14",
      "resolved": "https://registry.npmjs.org/@reactflow/controls/-/controls-11.2.14.tgz",
      "integrity": "sha512-MiJp5VldFD7FrqaBNIrQ85dxChrG6ivuZ+dcFhPQUwOK3HfYgX2RHdBua+gx+40p5Vw5It3dVNp/my4Z3jF0dw==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "classcat": "^5.0.3",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/core": {
      "version": "11.11.4",
      "resolved": "https://registry.npmjs.org/@reactflow/core/-/core-11.11.4.tgz",
      "integrity": "sha512-H4vODklsjAq3AMq6Np4LE12i1I4Ta9PrDHuBR9GmL8uzTt2l2jh4CiQbEMpvMDcp7xi4be0hgXj+Ysodde/i7Q==",
      "license": "MIT",
      "dependencies": {
        "@types/d3": "^7.4.0",
        "@types/d3-drag": "^3.0.1",
        "@types/d3-selection": "^3.0.3",
        "@types/d3-zoom": "^3.0.1",
        "classcat": "^5.0.3",
        "d3-drag": "^3.0.0",
        "d3-selection": "^3.0.0",
        "d3-zoom": "^3.0.0",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/minimap": {
      "version": "11.7.14",
      "resolved": "https://registry.npmjs.org/@reactflow/minimap/-/minimap-11.7.14.tgz",
      "integrity": "sha512-mpwLKKrEAofgFJdkhwR5UQ1JYWlcAAL/ZU/bctBkuNTT1yqV+y0buoNVImsRehVYhJwffSWeSHaBR5/GJjlCSQ==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "@types/d3-selection": "^3.0.3",
        "@types/d3-zoom": "^3.0.1",
        "classcat": "^5.0.3",
        "d3-selection": "^3.0.0",
        "d3-zoom": "^3.0.0",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/node-resizer": {
      "version": "2.2.14",
      "resolved": "https://registry.npmjs.org/@reactflow/node-resizer/-/node-resizer-2.2.14.tgz",
      "integrity": "sha512-fwqnks83jUlYr6OHcdFEedumWKChTHRGw/kbCxj0oqBd+ekfs+SIp4ddyNU0pdx96JIm5iNFS0oNrmEiJbbSaA==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "classcat": "^5.0.4",
        "d3-drag": "^3.0.0",
        "d3-selection": "^3.0.0",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@reactflow/node-toolbar": {
      "version": "1.3.14",
      "resolved": "https://registry.npmjs.org/@reactflow/node-toolbar/-/node-toolbar-1.3.14.tgz",
      "integrity": "sha512-rbynXQnH/xFNu4P9H+hVqlEUafDCkEoCy0Dg9mG22Sg+rY/0ck6KkrAQrYrTgXusd+cEJOMK0uOOFCK2/5rSGQ==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/core": "11.11.4",
        "classcat": "^5.0.3",
        "zustand": "^4.4.1"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/@rolldown/pluginutils": {
      "version": "1.0.0-beta.27",
      "resolved": "https://registry.npmjs.org/@rolldown/pluginutils/-/pluginutils-1.0.0-beta.27.tgz",
      "integrity": "sha512-+d0F4MKMCbeVUJwG96uQ4SgAznZNSq93I3V+9NHA4OpvqG8mRCpGdKmK8l/dl02h2CCDHwW2FqilnTyDcAnqjA==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@rollup/rollup-android-arm-eabi": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm-eabi/-/rollup-android-arm-eabi-4.60.4.tgz",
      "integrity": "sha512-F5QXMSiFebS9hKZj02XhWLLnRpJ3B3AROP0tWbFBSj+6kCbg5m9j5JoHKd4mmSVy5mS/IMQloYgYxCuJC0fxEQ==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-android-arm64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-android-arm64/-/rollup-android-arm64-4.60.4.tgz",
      "integrity": "sha512-GxxTKApUpzRhof7poWvCJHRF51C67u1R7D6DiluBE8wKU1u5GWE8t+v81JvJYtbawoBFX1hLv5Ei4eVjkWokaw==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "android"
      ]
    },
    "node_modules/@rollup/rollup-darwin-arm64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-arm64/-/rollup-darwin-arm64-4.60.4.tgz",
      "integrity": "sha512-tua0TaJxMOB1R0V0RS1jFZ/RpURFDJIOR2A6jWwQeawuFyS4gBW+rntLRaQd0EQ4bd6Vp44Z2rXW+YYDBsj6IA==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-darwin-x64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-darwin-x64/-/rollup-darwin-x64-4.60.4.tgz",
      "integrity": "sha512-CSKq7MsP+5PFIcydhAiR1K0UhEI1A2jWXVKHPCBZ151yOutENwvnPocgVHkivu2kviURtCEB6zUQw0vs8RrhMg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-arm64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-arm64/-/rollup-freebsd-arm64-4.60.4.tgz",
      "integrity": "sha512-+O8OkVdyvXMtJEciu2wS/pzm1IxntEEQx3z5TAVy4l32G0etZn+RsA48ARRrFm6Ri8fvqPQfgrvNxSjKAbnd3g==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-freebsd-x64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-freebsd-x64/-/rollup-freebsd-x64-4.60.4.tgz",
      "integrity": "sha512-Iw3oMskH3AfNuhU0MSN7vNbdi4me/NiYo2azqPz/Le16zHSa+3RRmliCMWWQmh4lcndccU40xcJuTYJZxNo/lw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "freebsd"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-gnueabihf": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-gnueabihf/-/rollup-linux-arm-gnueabihf-4.60.4.tgz",
      "integrity": "sha512-EIPRXTVQpHyF8WOo219AD2yEltPehLTcTMz2fn6JsatLYSzQf00hj3rulF+yauOlF9/FtM2WpkT/hJh/KJFGhA==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm-musleabihf": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm-musleabihf/-/rollup-linux-arm-musleabihf-4.60.4.tgz",
      "integrity": "sha512-J3Yh9PzzF1Ovah2At+lHiGQdsYgArxBbXv/zHfSyaiFQEqvNv7DcW98pCrmdjCZBrqBiKrKKe2V+aaSGWuBe/w==",
      "cpu": [
        "arm"
      ],
      "dev": true,
      "libc": [
        "musl"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-gnu/-/rollup-linux-arm64-gnu-4.60.4.tgz",
      "integrity": "sha512-BFDEZMYfUvLn37ONE1yMBojPxnMlTFsdyNoqncT0qFq1mAfllL+ATMMJd8TeuVMiX84s1KbcxcZbXInmcO2mRg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-arm64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-arm64-musl/-/rollup-linux-arm64-musl-4.60.4.tgz",
      "integrity": "sha512-pc9EYOSlOgdQ2uPl1o9PF6/kLSgaUosia7gOuS8mB69IxJvlclko1MECXysjs5ryez1/5zjYqx3+xYU0TU6R1A==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "libc": [
        "musl"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-gnu/-/rollup-linux-loong64-gnu-4.60.4.tgz",
      "integrity": "sha512-NxnomyxYerDh5n4iLrNa+sH+Z+U4BMEE46V2PgQ/hoB909i8gV1M5wPojWg9fk1jWpO3IQnOs20K4wyZuFLEFQ==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-loong64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-loong64-musl/-/rollup-linux-loong64-musl-4.60.4.tgz",
      "integrity": "sha512-nbJnQ8a3z1mtmrwImCYhc6BGpThAyYVRQxw9uKSKG4wR6aAYno9sVjJ0zaZcW9BPJX1GbrDPf+SvdWjgTuDmnw==",
      "cpu": [
        "loong64"
      ],
      "dev": true,
      "libc": [
        "musl"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-gnu/-/rollup-linux-ppc64-gnu-4.60.4.tgz",
      "integrity": "sha512-2EU6acNrQLd8tYvo/LXW535wupT3m6fo7HKo6lr7ktQoItxTyOL1ZCR/GfGCuXl2vR+zmfI6eRXkSemafv+iVg==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-ppc64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-ppc64-musl/-/rollup-linux-ppc64-musl-4.60.4.tgz",
      "integrity": "sha512-WeBtoMuaMxiiIrO2IYP3xs6GMWkJP2C0EoT8beTLkUPmzV1i/UcOSVw1d5r9KBODtHKilG5yFxsGRnBbK3wJ4A==",
      "cpu": [
        "ppc64"
      ],
      "dev": true,
      "libc": [
        "musl"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-gnu/-/rollup-linux-riscv64-gnu-4.60.4.tgz",
      "integrity": "sha512-FJHFfqpKUI3A10WrWKiFbBZ7yVbGT4q4B5o1qKFFojqpaYoh9LrQgqWCmmcxQzVSXYtyB5bzkXrYzlHTs21MYA==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-riscv64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-riscv64-musl/-/rollup-linux-riscv64-musl-4.60.4.tgz",
      "integrity": "sha512-mcEl6CUT5IAUmQf1m9FYSmVqCJlpQ8r8eyftFUHG8i9OhY7BkBXSUdnLH5DOf0wCOjcP9v/QO93zpmF1SptCCw==",
      "cpu": [
        "riscv64"
      ],
      "dev": true,
      "libc": [
        "musl"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-s390x-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-s390x-gnu/-/rollup-linux-s390x-gnu-4.60.4.tgz",
      "integrity": "sha512-ynt3JxVd2w2buzoKDWIyiV1pJW93xlQic1THVLXilz429oijRpSHivZAgp65KBu+cMcgf1eVVjdnTLvPxgCuoQ==",
      "cpu": [
        "s390x"
      ],
      "dev": true,
      "libc": [
        "glibc"
      ],
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-gnu/-/rollup-linux-x64-gnu-4.60.4.tgz",
      "integrity": "sha512-Boiz5+MsaROEWDf+GGEwF8VMHGhlUoQMtIPjOgA5fv4osupqTVnJteQNKJwUcnUog2G55jYXH7KZFFiJe0TEzQ==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-linux-x64-musl": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-linux-x64-musl/-/rollup-linux-x64-musl-4.60.4.tgz",
      "integrity": "sha512-+qfSY27qIrFfI/Hom04KYFw3GKZSGU4lXus51wsb5EuySfFlWRwjkKWoE9emgRw/ukoT4Udsj4W/+xxG8VbPKg==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "linux"
      ]
    },
    "node_modules/@rollup/rollup-openbsd-x64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openbsd-x64/-/rollup-openbsd-x64-4.60.4.tgz",
      "integrity": "sha512-VpTfOPHgVXEBeeR8hZ2O0F3aSso+JDWqTWmTmzcQKted54IAdUVbxE+j/MVxUsKa8L20HJhv3vUezVPoquqWjA==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openbsd"
      ]
    },
    "node_modules/@rollup/rollup-openharmony-arm64": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-openharmony-arm64/-/rollup-openharmony-arm64-4.60.4.tgz",
      "integrity": "sha512-IPOsh5aRYuLv/nkU51X10Bf75Bsf6+gZdx1X+QP5QM6lIJFHHqbHLG0uJn/hWthzo13UAc2umiUorqZy3axoZg==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "openharmony"
      ]
    },
    "node_modules/@rollup/rollup-win32-arm64-msvc": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-arm64-msvc/-/rollup-win32-arm64-msvc-4.60.4.tgz",
      "integrity": "sha512-4QzE9E81OohJ/HKzHhsqU+zcYYojVOXlFMs1DdyMT6qXl/niOH7AVElmmEdUNHHS/oRkc++d5k6Vy85zFs0DEw==",
      "cpu": [
        "arm64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-ia32-msvc": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-ia32-msvc/-/rollup-win32-ia32-msvc-4.60.4.tgz",
      "integrity": "sha512-zTPgT1YuHHcd+Tmx7h8aml0FWFVelV5N54oHow9SLj+GfoDy/huQ+UV396N/C7KpMDMiPspRktzM1/0r1usYEA==",
      "cpu": [
        "ia32"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-gnu": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-gnu/-/rollup-win32-x64-gnu-4.60.4.tgz",
      "integrity": "sha512-DRS4G7mi9lJxqEDezIkKCaUIKCrLUUDCUaCsTPCi/rtqaC6D/jjwslMQyiDU50Ka0JKpeXeRBFBAXwArY52vBw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@rollup/rollup-win32-x64-msvc": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/@rollup/rollup-win32-x64-msvc/-/rollup-win32-x64-msvc-4.60.4.tgz",
      "integrity": "sha512-QVTUovf40zgTqlFVrKA1uXMVvU2QWEFWfAH8Wdc48IxLvrJMQVMBRjuQyUpzZCDkakImib9eVazbWlC6ksWtJw==",
      "cpu": [
        "x64"
      ],
      "dev": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "win32"
      ]
    },
    "node_modules/@types/babel__core": {
      "version": "7.20.5",
      "resolved": "https://registry.npmjs.org/@types/babel__core/-/babel__core-7.20.5.tgz",
      "integrity": "sha512-qoQprZvz5wQFJwMDqeseRXWv3rqMvhgpbXFfVyWhbx9X47POIA6i/+dXefEmZKoAgOaTdaIgNSMqMIU61yRyzA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/parser": "^7.20.7",
        "@babel/types": "^7.20.7",
        "@types/babel__generator": "*",
        "@types/babel__template": "*",
        "@types/babel__traverse": "*"
      }
    },
    "node_modules/@types/babel__generator": {
      "version": "7.27.0",
      "resolved": "https://registry.npmjs.org/@types/babel__generator/-/babel__generator-7.27.0.tgz",
      "integrity": "sha512-ufFd2Xi92OAVPYsy+P4n7/U7e68fex0+Ee8gSG9KX7eo084CWiQ4sdxktvdl0bOPupXtVJPY19zk6EwWqUQ8lg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.0.0"
      }
    },
    "node_modules/@types/babel__template": {
      "version": "7.4.4",
      "resolved": "https://registry.npmjs.org/@types/babel__template/-/babel__template-7.4.4.tgz",
      "integrity": "sha512-h/NUaSyG5EyxBIp8YRxo4RMe2/qQgvyowRwVMzhYhBCONbW8PUsg4lkFMrhgZhUe5z3L3MiLDuvyJ/CaPa2A8A==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/parser": "^7.1.0",
        "@babel/types": "^7.0.0"
      }
    },
    "node_modules/@types/babel__traverse": {
      "version": "7.28.0",
      "resolved": "https://registry.npmjs.org/@types/babel__traverse/-/babel__traverse-7.28.0.tgz",
      "integrity": "sha512-8PvcXf70gTDZBgt9ptxJ8elBeBjcLOAcOtoO/mPJjtji1+CdGbHgm77om1GrsPxsiE+uXIpNSK64UYaIwQXd4Q==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/types": "^7.28.2"
      }
    },
    "node_modules/@types/d3": {
      "version": "7.4.3",
      "resolved": "https://registry.npmjs.org/@types/d3/-/d3-7.4.3.tgz",
      "integrity": "sha512-lZXZ9ckh5R8uiFVt8ogUNf+pIrK4EsWrx2Np75WvF/eTpJ0FMHNhjXk8CKEx/+gpHbNQyJWehbFaTvqmHWB3ww==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-array": "*",
        "@types/d3-axis": "*",
        "@types/d3-brush": "*",
        "@types/d3-chord": "*",
        "@types/d3-color": "*",
        "@types/d3-contour": "*",
        "@types/d3-delaunay": "*",
        "@types/d3-dispatch": "*",
        "@types/d3-drag": "*",
        "@types/d3-dsv": "*",
        "@types/d3-ease": "*",
        "@types/d3-fetch": "*",
        "@types/d3-force": "*",
        "@types/d3-format": "*",
        "@types/d3-geo": "*",
        "@types/d3-hierarchy": "*",
        "@types/d3-interpolate": "*",
        "@types/d3-path": "*",
        "@types/d3-polygon": "*",
        "@types/d3-quadtree": "*",
        "@types/d3-random": "*",
        "@types/d3-scale": "*",
        "@types/d3-scale-chromatic": "*",
        "@types/d3-selection": "*",
        "@types/d3-shape": "*",
        "@types/d3-time": "*",
        "@types/d3-time-format": "*",
        "@types/d3-timer": "*",
        "@types/d3-transition": "*",
        "@types/d3-zoom": "*"
      }
    },
    "node_modules/@types/d3-array": {
      "version": "3.2.2",
      "resolved": "https://registry.npmjs.org/@types/d3-array/-/d3-array-3.2.2.tgz",
      "integrity": "sha512-hOLWVbm7uRza0BYXpIIW5pxfrKe0W+D5lrFiAEYR+pb6w3N2SwSMaJbXdUfSEv+dT4MfHBLtn5js0LAWaO6otw==",
      "license": "MIT"
    },
    "node_modules/@types/d3-axis": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-axis/-/d3-axis-3.0.6.tgz",
      "integrity": "sha512-pYeijfZuBd87T0hGn0FO1vQ/cgLk6E1ALJjfkC0oJ8cbwkZl3TpgS8bVBLZN+2jjGgg38epgxb2zmoGtSfvgMw==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/d3-brush": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-brush/-/d3-brush-3.0.6.tgz",
      "integrity": "sha512-nH60IZNNxEcrh6L1ZSMNA28rj27ut/2ZmI3r96Zd+1jrZD++zD3LsMIjWlvg4AYrHn/Pqz4CF3veCxGjtbqt7A==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/d3-chord": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-chord/-/d3-chord-3.0.6.tgz",
      "integrity": "sha512-LFYWWd8nwfwEmTZG9PfQxd17HbNPksHBiJHaKuY1XeqscXacsS2tyoo6OdRsjf+NQYeB6XrNL3a25E3gH69lcg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-color": {
      "version": "3.1.3",
      "resolved": "https://registry.npmjs.org/@types/d3-color/-/d3-color-3.1.3.tgz",
      "integrity": "sha512-iO90scth9WAbmgv7ogoq57O9YpKmFBbmoEoCHDB2xMBY0+/KVrqAaCDyCE16dUspeOvIxFFRI+0sEtqDqy2b4A==",
      "license": "MIT"
    },
    "node_modules/@types/d3-contour": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-contour/-/d3-contour-3.0.6.tgz",
      "integrity": "sha512-BjzLgXGnCWjUSYGfH1cpdo41/hgdWETu4YxpezoztawmqsvCeep+8QGfiY6YbDvfgHz/DkjeIkkZVJavB4a3rg==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-array": "*",
        "@types/geojson": "*"
      }
    },
    "node_modules/@types/d3-delaunay": {
      "version": "6.0.4",
      "resolved": "https://registry.npmjs.org/@types/d3-delaunay/-/d3-delaunay-6.0.4.tgz",
      "integrity": "sha512-ZMaSKu4THYCU6sV64Lhg6qjf1orxBthaC161plr5KuPHo3CNm8DTHiLw/5Eq2b6TsNP0W0iJrUOFscY6Q450Hw==",
      "license": "MIT"
    },
    "node_modules/@types/d3-dispatch": {
      "version": "3.0.7",
      "resolved": "https://registry.npmjs.org/@types/d3-dispatch/-/d3-dispatch-3.0.7.tgz",
      "integrity": "sha512-5o9OIAdKkhN1QItV2oqaE5KMIiXAvDWBDPrD85e58Qlz1c1kI/J0NcqbEG88CoTwJrYe7ntUCVfeUl2UJKbWgA==",
      "license": "MIT"
    },
    "node_modules/@types/d3-drag": {
      "version": "3.0.7",
      "resolved": "https://registry.npmjs.org/@types/d3-drag/-/d3-drag-3.0.7.tgz",
      "integrity": "sha512-HE3jVKlzU9AaMazNufooRJ5ZpWmLIoc90A37WU2JMmeq28w1FQqCZswHZ3xR+SuxYftzHq6WU6KJHvqxKzTxxQ==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/d3-dsv": {
      "version": "3.0.7",
      "resolved": "https://registry.npmjs.org/@types/d3-dsv/-/d3-dsv-3.0.7.tgz",
      "integrity": "sha512-n6QBF9/+XASqcKK6waudgL0pf/S5XHPPI8APyMLLUHd8NqouBGLsU8MgtO7NINGtPBtk9Kko/W4ea0oAspwh9g==",
      "license": "MIT"
    },
    "node_modules/@types/d3-ease": {
      "version": "3.0.2",
      "resolved": "https://registry.npmjs.org/@types/d3-ease/-/d3-ease-3.0.2.tgz",
      "integrity": "sha512-NcV1JjO5oDzoK26oMzbILE6HW7uVXOHLQvHshBUW4UMdZGfiY6v5BeQwh9a9tCzv+CeefZQHJt5SRgK154RtiA==",
      "license": "MIT"
    },
    "node_modules/@types/d3-fetch": {
      "version": "3.0.7",
      "resolved": "https://registry.npmjs.org/@types/d3-fetch/-/d3-fetch-3.0.7.tgz",
      "integrity": "sha512-fTAfNmxSb9SOWNB9IoG5c8Hg6R+AzUHDRlsXsDZsNp6sxAEOP0tkP3gKkNSO/qmHPoBFTxNrjDprVHDQDvo5aA==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-dsv": "*"
      }
    },
    "node_modules/@types/d3-force": {
      "version": "3.0.10",
      "resolved": "https://registry.npmjs.org/@types/d3-force/-/d3-force-3.0.10.tgz",
      "integrity": "sha512-ZYeSaCF3p73RdOKcjj+swRlZfnYpK1EbaDiYICEEp5Q6sUiqFaFQ9qgoshp5CzIyyb/yD09kD9o2zEltCexlgw==",
      "license": "MIT"
    },
    "node_modules/@types/d3-format": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/@types/d3-format/-/d3-format-3.0.4.tgz",
      "integrity": "sha512-fALi2aI6shfg7vM5KiR1wNJnZ7r6UuggVqtDA+xiEdPZQwy/trcQaHnwShLuLdta2rTymCNpxYTiMZX/e09F4g==",
      "license": "MIT"
    },
    "node_modules/@types/d3-geo": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/@types/d3-geo/-/d3-geo-3.1.0.tgz",
      "integrity": "sha512-856sckF0oP/diXtS4jNsiQw/UuK5fQG8l/a9VVLeSouf1/PPbBE1i1W852zVwKwYCBkFJJB7nCFTbk6UMEXBOQ==",
      "license": "MIT",
      "dependencies": {
        "@types/geojson": "*"
      }
    },
    "node_modules/@types/d3-hierarchy": {
      "version": "3.1.7",
      "resolved": "https://registry.npmjs.org/@types/d3-hierarchy/-/d3-hierarchy-3.1.7.tgz",
      "integrity": "sha512-tJFtNoYBtRtkNysX1Xq4sxtjK8YgoWUNpIiUee0/jHGRwqvzYxkq0hGVbbOGSz+JgFxxRu4K8nb3YpG3CMARtg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-interpolate": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/@types/d3-interpolate/-/d3-interpolate-3.0.4.tgz",
      "integrity": "sha512-mgLPETlrpVV1YRJIglr4Ez47g7Yxjl1lj7YKsiMCb27VJH9W8NVM6Bb9d8kkpG/uAQS5AmbA48q2IAolKKo1MA==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-color": "*"
      }
    },
    "node_modules/@types/d3-path": {
      "version": "3.1.1",
      "resolved": "https://registry.npmjs.org/@types/d3-path/-/d3-path-3.1.1.tgz",
      "integrity": "sha512-VMZBYyQvbGmWyWVea0EHs/BwLgxc+MKi1zLDCONksozI4YJMcTt8ZEuIR4Sb1MMTE8MMW49v0IwI5+b7RmfWlg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-polygon": {
      "version": "3.0.2",
      "resolved": "https://registry.npmjs.org/@types/d3-polygon/-/d3-polygon-3.0.2.tgz",
      "integrity": "sha512-ZuWOtMaHCkN9xoeEMr1ubW2nGWsp4nIql+OPQRstu4ypeZ+zk3YKqQT0CXVe/PYqrKpZAi+J9mTs05TKwjXSRA==",
      "license": "MIT"
    },
    "node_modules/@types/d3-quadtree": {
      "version": "3.0.6",
      "resolved": "https://registry.npmjs.org/@types/d3-quadtree/-/d3-quadtree-3.0.6.tgz",
      "integrity": "sha512-oUzyO1/Zm6rsxKRHA1vH0NEDG58HrT5icx/azi9MF1TWdtttWl0UIUsjEQBBh+SIkrpd21ZjEv7ptxWys1ncsg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-random": {
      "version": "3.0.3",
      "resolved": "https://registry.npmjs.org/@types/d3-random/-/d3-random-3.0.3.tgz",
      "integrity": "sha512-Imagg1vJ3y76Y2ea0871wpabqp613+8/r0mCLEBfdtqC7xMSfj9idOnmBYyMoULfHePJyxMAw3nWhJxzc+LFwQ==",
      "license": "MIT"
    },
    "node_modules/@types/d3-scale": {
      "version": "4.0.9",
      "resolved": "https://registry.npmjs.org/@types/d3-scale/-/d3-scale-4.0.9.tgz",
      "integrity": "sha512-dLmtwB8zkAeO/juAMfnV+sItKjlsw2lKdZVVy6LRr0cBmegxSABiLEpGVmSJJ8O08i4+sGR6qQtb6WtuwJdvVw==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-time": "*"
      }
    },
    "node_modules/@types/d3-scale-chromatic": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/@types/d3-scale-chromatic/-/d3-scale-chromatic-3.1.0.tgz",
      "integrity": "sha512-iWMJgwkK7yTRmWqRB5plb1kadXyQ5Sj8V/zYlFGMUBbIPKQScw+Dku9cAAMgJG+z5GYDoMjWGLVOvjghDEFnKQ==",
      "license": "MIT"
    },
    "node_modules/@types/d3-selection": {
      "version": "3.0.11",
      "resolved": "https://registry.npmjs.org/@types/d3-selection/-/d3-selection-3.0.11.tgz",
      "integrity": "sha512-bhAXu23DJWsrI45xafYpkQ4NtcKMwWnAC/vKrd2l+nxMFuvOT3XMYTIj2opv8vq8AO5Yh7Qac/nSeP/3zjTK0w==",
      "license": "MIT"
    },
    "node_modules/@types/d3-shape": {
      "version": "3.1.8",
      "resolved": "https://registry.npmjs.org/@types/d3-shape/-/d3-shape-3.1.8.tgz",
      "integrity": "sha512-lae0iWfcDeR7qt7rA88BNiqdvPS5pFVPpo5OfjElwNaT2yyekbM0C9vK+yqBqEmHr6lDkRnYNoTBYlAgJa7a4w==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-path": "*"
      }
    },
    "node_modules/@types/d3-time": {
      "version": "3.0.4",
      "resolved": "https://registry.npmjs.org/@types/d3-time/-/d3-time-3.0.4.tgz",
      "integrity": "sha512-yuzZug1nkAAaBlBBikKZTgzCeA+k1uy4ZFwWANOfKw5z5LRhV0gNA7gNkKm7HoK+HRN0wX3EkxGk0fpbWhmB7g==",
      "license": "MIT"
    },
    "node_modules/@types/d3-time-format": {
      "version": "4.0.3",
      "resolved": "https://registry.npmjs.org/@types/d3-time-format/-/d3-time-format-4.0.3.tgz",
      "integrity": "sha512-5xg9rC+wWL8kdDj153qZcsJ0FWiFt0J5RB6LYUNZjwSnesfblqrI/bJ1wBdJ8OQfncgbJG5+2F+qfqnqyzYxyg==",
      "license": "MIT"
    },
    "node_modules/@types/d3-timer": {
      "version": "3.0.2",
      "resolved": "https://registry.npmjs.org/@types/d3-timer/-/d3-timer-3.0.2.tgz",
      "integrity": "sha512-Ps3T8E8dZDam6fUyNiMkekK3XUsaUEik+idO9/YjPtfj2qruF8tFBXS7XhtE4iIXBLxhmLjP3SXpLhVf21I9Lw==",
      "license": "MIT"
    },
    "node_modules/@types/d3-transition": {
      "version": "3.0.9",
      "resolved": "https://registry.npmjs.org/@types/d3-transition/-/d3-transition-3.0.9.tgz",
      "integrity": "sha512-uZS5shfxzO3rGlu0cC3bjmMFKsXv+SmZZcgp0KD22ts4uGXp5EVYGzu/0YdwZeKmddhcAccYtREJKkPfXkZuCg==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/d3-zoom": {
      "version": "3.0.8",
      "resolved": "https://registry.npmjs.org/@types/d3-zoom/-/d3-zoom-3.0.8.tgz",
      "integrity": "sha512-iqMC4/YlFCSlO8+2Ii1GGGliCAY4XdeG748w5vQUbevlbDu0zSjH/+jojorQVBK/se0j6DUFNPBGSqD3YWYnDw==",
      "license": "MIT",
      "dependencies": {
        "@types/d3-interpolate": "*",
        "@types/d3-selection": "*"
      }
    },
    "node_modules/@types/estree": {
      "version": "1.0.8",
      "resolved": "https://registry.npmjs.org/@types/estree/-/estree-1.0.8.tgz",
      "integrity": "sha512-dWHzHa2WqEXI/O1E9OjrocMTKJl2mSrEolh1Iomrv6U+JuNwaHXsXx9bLu5gG7BUWFIN0skIQJQ/L1rIex4X6w==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/@types/geojson": {
      "version": "7946.0.16",
      "resolved": "https://registry.npmjs.org/@types/geojson/-/geojson-7946.0.16.tgz",
      "integrity": "sha512-6C8nqWur3j98U6+lXDfTUWIfgvZU+EumvpHKcYjujKH7woYyLj2sUmff0tRhrqM7BohUw7Pz3ZB1jj2gW9Fvmg==",
      "license": "MIT"
    },
    "node_modules/@types/prop-types": {
      "version": "15.7.15",
      "resolved": "https://registry.npmjs.org/@types/prop-types/-/prop-types-15.7.15.tgz",
      "integrity": "sha512-F6bEyamV9jKGAFBEmlQnesRPGOQqS2+Uwi0Em15xenOxHaf2hv6L8YCVn3rPdPJOiJfPiCnLIRyvwVaqMY3MIw==",
      "devOptional": true,
      "license": "MIT"
    },
    "node_modules/@types/react": {
      "version": "18.3.29",
      "resolved": "https://registry.npmjs.org/@types/react/-/react-18.3.29.tgz",
      "integrity": "sha512-ch0qJdr2JY0r04NXSprbK6TXOgnaJ1Tz23fm5W+z0/CBah6BSBc3n96h7K9GOtwh0HrilNWHIBzE1Ko4Dcw/Wg==",
      "devOptional": true,
      "license": "MIT",
      "dependencies": {
        "@types/prop-types": "*",
        "csstype": "^3.2.2"
      }
    },
    "node_modules/@types/react-dom": {
      "version": "18.3.7",
      "resolved": "https://registry.npmjs.org/@types/react-dom/-/react-dom-18.3.7.tgz",
      "integrity": "sha512-MEe3UeoENYVFXzoXEWsvcpg6ZvlrFNlOQ7EOsvhI3CfAXwzPfO8Qwuxd40nepsYKqyyVQnTdEfv68q91yLcKrQ==",
      "dev": true,
      "license": "MIT",
      "peerDependencies": {
        "@types/react": "^18.0.0"
      }
    },
    "node_modules/@types/trusted-types": {
      "version": "2.0.7",
      "resolved": "https://registry.npmjs.org/@types/trusted-types/-/trusted-types-2.0.7.tgz",
      "integrity": "sha512-ScaPdn1dQczgbl0QFTeTOmVHFULt394XJgOQNoyVhZ6r2vLnMLJfBPd53SB52T/3G36VI1/g2MZaX0cwDuXsfw==",
      "license": "MIT",
      "optional": true
    },
    "node_modules/@vitejs/plugin-react": {
      "version": "4.7.0",
      "resolved": "https://registry.npmjs.org/@vitejs/plugin-react/-/plugin-react-4.7.0.tgz",
      "integrity": "sha512-gUu9hwfWvvEDBBmgtAowQCojwZmJ5mcLn3aufeCsitijs3+f2NsrPtlAWIR6OPiqljl96GVCUbLe0HyqIpVaoA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@babel/core": "^7.28.0",
        "@babel/plugin-transform-react-jsx-self": "^7.27.1",
        "@babel/plugin-transform-react-jsx-source": "^7.27.1",
        "@rolldown/pluginutils": "1.0.0-beta.27",
        "@types/babel__core": "^7.20.5",
        "react-refresh": "^0.17.0"
      },
      "engines": {
        "node": "^14.18.0 || >=16.0.0"
      },
      "peerDependencies": {
        "vite": "^4.2.0 || ^5.0.0 || ^6.0.0 || ^7.0.0"
      }
    },
    "node_modules/agent-base": {
      "version": "6.0.2",
      "resolved": "https://registry.npmjs.org/agent-base/-/agent-base-6.0.2.tgz",
      "integrity": "sha512-RZNwNclF7+MS/8bDg70amg32dyeZGZxiDuQmZxKLAlQjr3jGyLx+4Kkk58UO7D2QdgFIQCovuSuZESne6RG6XQ==",
      "license": "MIT",
      "dependencies": {
        "debug": "4"
      },
      "engines": {
        "node": ">= 6.0.0"
      }
    },
    "node_modules/any-promise": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/any-promise/-/any-promise-1.3.0.tgz",
      "integrity": "sha512-7UvmKalWRt1wgjL1RrGxoSJW/0QZFIegpeGvZG9kjp8vrRu55XTHbwnqq2GpXm9uLbcuhxm3IqX9OB4MZR1b2A==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/anymatch": {
      "version": "3.1.3",
      "resolved": "https://registry.npmjs.org/anymatch/-/anymatch-3.1.3.tgz",
      "integrity": "sha512-KMReFUr0B4t+D+OBkjR3KYqvocp2XaSzO55UcB6mgQMd3KbcE+mWTyvVV7D/zsdEbNnV6acZUutkiHQXvTr1Rw==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "normalize-path": "^3.0.0",
        "picomatch": "^2.0.4"
      },
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/arg": {
      "version": "5.0.2",
      "resolved": "https://registry.npmjs.org/arg/-/arg-5.0.2.tgz",
      "integrity": "sha512-PYjyFOLKQ9y57JvQ6QLo8dAgNqswh8M1RMJYdQduT6xbWSgK36P/Z/v+p888pM69jMMfS8Xd8F6I1kQ/I9HUGg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/argparse": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/argparse/-/argparse-2.0.1.tgz",
      "integrity": "sha512-8+9WqebbFzpX9OR+Wa6O29asIogeRMzcGtAINdpMHHyAg10f05aSFVBbcEqGf/PXw1EjAZ+q2/bEBg3DvurK3Q==",
      "license": "Python-2.0"
    },
    "node_modules/asynckit": {
      "version": "0.4.0",
      "resolved": "https://registry.npmjs.org/asynckit/-/asynckit-0.4.0.tgz",
      "integrity": "sha512-Oei9OH4tRh0YqU3GxhX79dM/mwVgvbZJaSNaRk+bshkj0S5cfHcgYakreBjrHwatXKbz+IoIdYLxrKim2MjW0Q==",
      "license": "MIT"
    },
    "node_modules/autoprefixer": {
      "version": "10.5.0",
      "resolved": "https://registry.npmjs.org/autoprefixer/-/autoprefixer-10.5.0.tgz",
      "integrity": "sha512-FMhOoZV4+qR6aTUALKX2rEqGG+oyATvwBt9IIzVR5rMa2HRWPkxf+P+PAJLD1I/H5/II+HuZcBJYEFBpq39ong==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/autoprefixer"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "browserslist": "^4.28.2",
        "caniuse-lite": "^1.0.30001787",
        "fraction.js": "^5.3.4",
        "picocolors": "^1.1.1",
        "postcss-value-parser": "^4.2.0"
      },
      "bin": {
        "autoprefixer": "bin/autoprefixer"
      },
      "engines": {
        "node": "^10 || ^12 || >=14"
      },
      "peerDependencies": {
        "postcss": "^8.1.0"
      }
    },
    "node_modules/axios": {
      "version": "1.16.1",
      "resolved": "https://registry.npmjs.org/axios/-/axios-1.16.1.tgz",
      "integrity": "sha512-caYkukvroVPO8KrzuJEb50Hm07KwfBZPEC3VeFHTsqWHvKTsy54hjJz9BS/cdaypROE2rH6xvm9mHX4fgWkr3A==",
      "license": "MIT",
      "dependencies": {
        "follow-redirects": "^1.16.0",
        "form-data": "^4.0.5",
        "https-proxy-agent": "^5.0.1",
        "proxy-from-env": "^2.1.0"
      }
    },
    "node_modules/baseline-browser-mapping": {
      "version": "2.10.31",
      "resolved": "https://registry.npmjs.org/baseline-browser-mapping/-/baseline-browser-mapping-2.10.31.tgz",
      "integrity": "sha512-MujYO3eP72uvmSE0i4wltsodRfIpZATP3jvzRNRGGxgzId7aVocVJJV3nf01qnzzKFGxQVC9bpWxl5cjxTr/7Q==",
      "dev": true,
      "license": "Apache-2.0",
      "bin": {
        "baseline-browser-mapping": "dist/cli.cjs"
      },
      "engines": {
        "node": ">=6.0.0"
      }
    },
    "node_modules/binary-extensions": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/binary-extensions/-/binary-extensions-2.3.0.tgz",
      "integrity": "sha512-Ceh+7ox5qe7LJuLHoY0feh3pHuUDHAcRUeyL2VYghZwfpkNIy/+8Ocg0a3UuSoYzavmylwuLWQOf3hl0jjMMIw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=8"
      },
      "funding": {
        "url": "https://github.com/sponsors/sindresorhus"
      }
    },
    "node_modules/braces": {
      "version": "3.0.3",
      "resolved": "https://registry.npmjs.org/braces/-/braces-3.0.3.tgz",
      "integrity": "sha512-yQbXgO/OSZVD2IsiLlro+7Hf6Q18EJrKSEsdoMzKePKXct3gvD8oLcOQdIzGupr5Fj+EDe8gO/lxc1BzfMpxvA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "fill-range": "^7.1.1"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/browserslist": {
      "version": "4.28.2",
      "resolved": "https://registry.npmjs.org/browserslist/-/browserslist-4.28.2.tgz",
      "integrity": "sha512-48xSriZYYg+8qXna9kwqjIVzuQxi+KYWp2+5nCYnYKPTr0LvD89Jqk2Or5ogxz0NUMfIjhh2lIUX/LyX9B4oIg==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/browserslist"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "baseline-browser-mapping": "^2.10.12",
        "caniuse-lite": "^1.0.30001782",
        "electron-to-chromium": "^1.5.328",
        "node-releases": "^2.0.36",
        "update-browserslist-db": "^1.2.3"
      },
      "bin": {
        "browserslist": "cli.js"
      },
      "engines": {
        "node": "^6 || ^7 || ^8 || ^9 || ^10 || ^11 || ^12 || >=13.7"
      }
    },
    "node_modules/call-bind-apply-helpers": {
      "version": "1.0.2",
      "resolved": "https://registry.npmjs.org/call-bind-apply-helpers/-/call-bind-apply-helpers-1.0.2.tgz",
      "integrity": "sha512-Sp1ablJ0ivDkSzjcaJdxEunN5/XvksFJ2sMBFfq6x0ryhQV/2b/KwFe21cMpmHtPOSij8K99/wSfoEuTObmuMQ==",
      "license": "MIT",
      "dependencies": {
        "es-errors": "^1.3.0",
        "function-bind": "^1.1.2"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/camelcase-css": {
      "version": "2.0.1",
      "resolved": "https://registry.npmjs.org/camelcase-css/-/camelcase-css-2.0.1.tgz",
      "integrity": "sha512-QOSvevhslijgYwRx6Rv7zKdMF8lbRmx+uQGx2+vDc+KI/eBnsy9kit5aj23AgGu3pa4t9AgwbnXWqS+iOY+2aA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/caniuse-lite": {
      "version": "1.0.30001793",
      "resolved": "https://registry.npmjs.org/caniuse-lite/-/caniuse-lite-1.0.30001793.tgz",
      "integrity": "sha512-iwSsYWaCOoh26cV8NwNRViHlrfUvYsHDfRVcbtmw0Kg6PJIZZXwMkj1442FYLBGkeUf1juAsU3DTfxW579mrPA==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/caniuse-lite"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "CC-BY-4.0"
    },
    "node_modules/chokidar": {
      "version": "3.6.0",
      "resolved": "https://registry.npmjs.org/chokidar/-/chokidar-3.6.0.tgz",
      "integrity": "sha512-7VT13fmjotKpGipCW9JEQAusEPE+Ei8nl6/g4FBAmIm0GOOLMua9NDDo/DWp0ZAxCr3cPq5ZpBqmPAQgDda2Pw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "anymatch": "~3.1.2",
        "braces": "~3.0.2",
        "glob-parent": "~5.1.2",
        "is-binary-path": "~2.1.0",
        "is-glob": "~4.0.1",
        "normalize-path": "~3.0.0",
        "readdirp": "~3.6.0"
      },
      "engines": {
        "node": ">= 8.10.0"
      },
      "funding": {
        "url": "https://paulmillr.com/funding/"
      },
      "optionalDependencies": {
        "fsevents": "~2.3.2"
      }
    },
    "node_modules/chokidar/node_modules/glob-parent": {
      "version": "5.1.2",
      "resolved": "https://registry.npmjs.org/glob-parent/-/glob-parent-5.1.2.tgz",
      "integrity": "sha512-AOIgSQCepiJYwP3ARnGx+5VnTu2HBYdzbGP45eLw1vr3zB3vZLeyed1sC9hnbcOc9/SrMyM5RPQrkGz4aS9Zow==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "is-glob": "^4.0.1"
      },
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/classcat": {
      "version": "5.0.5",
      "resolved": "https://registry.npmjs.org/classcat/-/classcat-5.0.5.tgz",
      "integrity": "sha512-JhZUT7JFcQy/EzW605k/ktHtncoo9vnyW/2GspNYwFlN1C/WmjuV/xtS04e9SOkL2sTdw0VAZ2UGCcQ9lR6p6w==",
      "license": "MIT"
    },
    "node_modules/clsx": {
      "version": "2.1.1",
      "resolved": "https://registry.npmjs.org/clsx/-/clsx-2.1.1.tgz",
      "integrity": "sha512-eYm0QWBtUrBWZWG0d386OGAw16Z995PiOVo2B7bjWSbHedGl5e0ZWaq65kOGgUSNesEIDkB9ISbTg/JK9dhCZA==",
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/combined-stream": {
      "version": "1.0.8",
      "resolved": "https://registry.npmjs.org/combined-stream/-/combined-stream-1.0.8.tgz",
      "integrity": "sha512-FQN4MRfuJeHf7cBbBMJFXhKSDq+2kAArBlmRBvcvFE5BB1HZKXtSFASDhdlz9zOYwxh8lDdnvmMOe/+5cdoEdg==",
      "license": "MIT",
      "dependencies": {
        "delayed-stream": "~1.0.0"
      },
      "engines": {
        "node": ">= 0.8"
      }
    },
    "node_modules/commander": {
      "version": "4.1.1",
      "resolved": "https://registry.npmjs.org/commander/-/commander-4.1.1.tgz",
      "integrity": "sha512-NOKm8xhkzAjzFx8B2v5OAHT+u5pRQc2UCa2Vq9jYL/31o2wi9mxBA7LIFs3sV5VSC49z6pEhfbMULvShKj26WA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/convert-source-map": {
      "version": "2.0.0",
      "resolved": "https://registry.npmjs.org/convert-source-map/-/convert-source-map-2.0.0.tgz",
      "integrity": "sha512-Kvp459HrV2FEJ1CAsi1Ku+MY3kasH19TFykTz2xWmMeq6bk2NU3XXvfJ+Q61m0xktWwt+1HSYf3JZsTms3aRJg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/cssesc": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/cssesc/-/cssesc-3.0.0.tgz",
      "integrity": "sha512-/Tb/JcjK111nNScGob5MNtsntNM1aCNUDipB/TkwZFhyDrrE47SOx/18wF2bbjgc3ZzCSKW1T5nt5EbFoAz/Vg==",
      "dev": true,
      "license": "MIT",
      "bin": {
        "cssesc": "bin/cssesc"
      },
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/csstype": {
      "version": "3.2.3",
      "resolved": "https://registry.npmjs.org/csstype/-/csstype-3.2.3.tgz",
      "integrity": "sha512-z1HGKcYy2xA8AGQfwrn0PAy+PB7X/GSj3UVJW9qKyn43xWa+gl5nXmU4qqLMRzWVLFC8KusUX8T/0kCiOYpAIQ==",
      "devOptional": true,
      "license": "MIT"
    },
    "node_modules/d3-color": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/d3-color/-/d3-color-3.1.0.tgz",
      "integrity": "sha512-zg/chbXyeBtMQ1LbD/WSoW2DpC3I0mpmPdW+ynRTj/x2DAWYrIY7qeZIHidozwV24m4iavr15lNwIwLxRmOxhA==",
      "license": "ISC",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-dispatch": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-dispatch/-/d3-dispatch-3.0.1.tgz",
      "integrity": "sha512-rzUyPU/S7rwUflMyLc1ETDeBj0NRuHKKAcvukozwhshr6g6c5d8zh4c2gQjY2bZ0dXeGLWc1PF174P2tVvKhfg==",
      "license": "ISC",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-drag": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/d3-drag/-/d3-drag-3.0.0.tgz",
      "integrity": "sha512-pWbUJLdETVA8lQNJecMxoXfH6x+mO2UQo8rSmZ+QqxcbyA3hfeprFgIT//HW2nlHChWeIIMwS2Fq+gEARkhTkg==",
      "license": "ISC",
      "dependencies": {
        "d3-dispatch": "1 - 3",
        "d3-selection": "3"
      },
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-ease": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-ease/-/d3-ease-3.0.1.tgz",
      "integrity": "sha512-wR/XK3D3XcLIZwpbvQwQ5fK+8Ykds1ip7A2Txe0yxncXSdq1L9skcG7blcedkOX+ZcgxGAmLX1FrRGbADwzi0w==",
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-interpolate": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-interpolate/-/d3-interpolate-3.0.1.tgz",
      "integrity": "sha512-3bYs1rOD33uo8aqJfKP3JWPAibgw8Zm2+L9vBKEHJ2Rg+viTR7o5Mmv5mZcieN+FRYaAOWX5SJATX6k1PWz72g==",
      "license": "ISC",
      "dependencies": {
        "d3-color": "1 - 3"
      },
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-selection": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/d3-selection/-/d3-selection-3.0.0.tgz",
      "integrity": "sha512-fmTRWbNMmsmWq6xJV8D19U/gw/bwrHfNXxrIN+HfZgnzqTHp9jOmKMhsTUjXOJnZOdZY9Q28y4yebKzqDKlxlQ==",
      "license": "ISC",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-timer": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-timer/-/d3-timer-3.0.1.tgz",
      "integrity": "sha512-ndfJ/JxxMd3nw31uyKoY2naivF+r29V+Lc0svZxe1JvvIRmi8hUsrMvdOwgS1o6uBHmiz91geQ0ylPP0aj1VUA==",
      "license": "ISC",
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/d3-transition": {
      "version": "3.0.1",
      "resolved": "https://registry.npmjs.org/d3-transition/-/d3-transition-3.0.1.tgz",
      "integrity": "sha512-ApKvfjsSR6tg06xrL434C0WydLr7JewBB3V+/39RMHsaXTOG0zmt/OAXeng5M5LBm0ojmxJrpomQVZ1aPvBL4w==",
      "license": "ISC",
      "dependencies": {
        "d3-color": "1 - 3",
        "d3-dispatch": "1 - 3",
        "d3-ease": "1 - 3",
        "d3-interpolate": "1 - 3",
        "d3-timer": "1 - 3"
      },
      "engines": {
        "node": ">=12"
      },
      "peerDependencies": {
        "d3-selection": "2 - 3"
      }
    },
    "node_modules/d3-zoom": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/d3-zoom/-/d3-zoom-3.0.0.tgz",
      "integrity": "sha512-b8AmV3kfQaqWAuacbPuNbL6vahnOJflOhexLzMMNLga62+/nh0JzvJ0aO/5a5MVgUFGS7Hu1P9P03o3fJkDCyw==",
      "license": "ISC",
      "dependencies": {
        "d3-dispatch": "1 - 3",
        "d3-drag": "2 - 3",
        "d3-interpolate": "1 - 3",
        "d3-selection": "2 - 3",
        "d3-transition": "2 - 3"
      },
      "engines": {
        "node": ">=12"
      }
    },
    "node_modules/debug": {
      "version": "4.4.3",
      "resolved": "https://registry.npmjs.org/debug/-/debug-4.4.3.tgz",
      "integrity": "sha512-RGwwWnwQvkVfavKVt22FGLw+xYSdzARwm0ru6DhTVA3umU5hZc28V3kO4stgYryrTlLpuvgI9GiijltAjNbcqA==",
      "license": "MIT",
      "dependencies": {
        "ms": "^2.1.3"
      },
      "engines": {
        "node": ">=6.0"
      },
      "peerDependenciesMeta": {
        "supports-color": {
          "optional": true
        }
      }
    },
    "node_modules/delayed-stream": {
      "version": "1.0.0",
      "resolved": "https://registry.npmjs.org/delayed-stream/-/delayed-stream-1.0.0.tgz",
      "integrity": "sha512-ZySD7Nf91aLB0RxL4KGrKHBXl7Eds1DAmEdcoVawXnLD7SDhpNgtuII2aAkg7a7QS41jxPSZ17p4VdGnMHk3MQ==",
      "license": "MIT",
      "engines": {
        "node": ">=0.4.0"
      }
    },
    "node_modules/didyoumean": {
      "version": "1.2.2",
      "resolved": "https://registry.npmjs.org/didyoumean/-/didyoumean-1.2.2.tgz",
      "integrity": "sha512-gxtyfqMg7GKyhQmb056K7M3xszy/myH8w+B4RT+QXBQsvAOdc3XymqDDPHx1BgPgsdAA5SIifona89YtRATDzw==",
      "dev": true,
      "license": "Apache-2.0"
    },
    "node_modules/dlv": {
      "version": "1.1.3",
      "resolved": "https://registry.npmjs.org/dlv/-/dlv-1.1.3.tgz",
      "integrity": "sha512-+HlytyjlPKnIG8XuRG8WvmBP8xs8P71y+SKKS6ZXWoEgLuePxtDoUEiH7WkdePWrQ5JBpE6aoVqfZfJUQkjXwA==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/dompurify": {
      "version": "3.4.5",
      "resolved": "https://registry.npmjs.org/dompurify/-/dompurify-3.4.5.tgz",
      "integrity": "sha512-OrwIBKsdNSVEeubdJ1HBv/wNENRM9ytAVCv7YXt//A3vPdVMNuACRqK9mXCGCBW2ln7BT/A4X0jXHo2Gu89miA==",
      "license": "(MPL-2.0 OR Apache-2.0)",
      "optionalDependencies": {
        "@types/trusted-types": "^2.0.7"
      }
    },
    "node_modules/dunder-proto": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/dunder-proto/-/dunder-proto-1.0.1.tgz",
      "integrity": "sha512-KIN/nDJBQRcXw0MLVhZE9iQHmG68qAVIBg9CqmUYjmQIhgij9U5MFvrqkUL5FbtyyzZuOeOt0zdeRe4UY7ct+A==",
      "license": "MIT",
      "dependencies": {
        "call-bind-apply-helpers": "^1.0.1",
        "es-errors": "^1.3.0",
        "gopd": "^1.2.0"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/electron-to-chromium": {
      "version": "1.5.360",
      "resolved": "https://registry.npmjs.org/electron-to-chromium/-/electron-to-chromium-1.5.360.tgz",
      "integrity": "sha512-GkcBt6YYAw9SxFWn+xVar4cLVGlXVuswwtRLBozi2zp0GjXs4ZnOrqV4zbXzg35n7w81hCkyJNYicgXlVHAmBA==",
      "dev": true,
      "license": "ISC"
    },
    "node_modules/es-define-property": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/es-define-property/-/es-define-property-1.0.1.tgz",
      "integrity": "sha512-e3nRfgfUZ4rNGL232gUgX06QNyyez04KdjFrF+LTRoOXmrOgFKDg4BCdsjW8EnT69eqdYGmRpJwiPVYNrCaW3g==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/es-errors": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/es-errors/-/es-errors-1.3.0.tgz",
      "integrity": "sha512-Zf5H2Kxt2xjTvbJvP2ZWLEICxA6j+hAmMzIlypy4xcBg1vKVnx89Wy0GbS+kf5cwCVFFzdCFh2XSCFNULS6csw==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/es-object-atoms": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/es-object-atoms/-/es-object-atoms-1.1.1.tgz",
      "integrity": "sha512-FGgH2h8zKNim9ljj7dankFPcICIK9Cp5bm+c2gQSYePhpaG5+esrLODihIorn+Pe6FGJzWhXQotPv73jTaldXA==",
      "license": "MIT",
      "dependencies": {
        "es-errors": "^1.3.0"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/es-set-tostringtag": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/es-set-tostringtag/-/es-set-tostringtag-2.1.0.tgz",
      "integrity": "sha512-j6vWzfrGVfyXxge+O0x5sh6cvxAog0a/4Rdd2K36zCMV5eJ+/+tOAngRO8cODMNWbVRdVlmGZQL2YS3yR8bIUA==",
      "license": "MIT",
      "dependencies": {
        "es-errors": "^1.3.0",
        "get-intrinsic": "^1.2.6",
        "has-tostringtag": "^1.0.2",
        "hasown": "^2.0.2"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/esbuild": {
      "version": "0.21.5",
      "resolved": "https://registry.npmjs.org/esbuild/-/esbuild-0.21.5.tgz",
      "integrity": "sha512-mg3OPMV4hXywwpoDxu3Qda5xCKQi+vCTZq8S9J/EpkhB2HzKXq4SNFZE3+NK93JYxc8VMSep+lOUSC/RVKaBqw==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "bin": {
        "esbuild": "bin/esbuild"
      },
      "engines": {
        "node": ">=12"
      },
      "optionalDependencies": {
        "@esbuild/aix-ppc64": "0.21.5",
        "@esbuild/android-arm": "0.21.5",
        "@esbuild/android-arm64": "0.21.5",
        "@esbuild/android-x64": "0.21.5",
        "@esbuild/darwin-arm64": "0.21.5",
        "@esbuild/darwin-x64": "0.21.5",
        "@esbuild/freebsd-arm64": "0.21.5",
        "@esbuild/freebsd-x64": "0.21.5",
        "@esbuild/linux-arm": "0.21.5",
        "@esbuild/linux-arm64": "0.21.5",
        "@esbuild/linux-ia32": "0.21.5",
        "@esbuild/linux-loong64": "0.21.5",
        "@esbuild/linux-mips64el": "0.21.5",
        "@esbuild/linux-ppc64": "0.21.5",
        "@esbuild/linux-riscv64": "0.21.5",
        "@esbuild/linux-s390x": "0.21.5",
        "@esbuild/linux-x64": "0.21.5",
        "@esbuild/netbsd-x64": "0.21.5",
        "@esbuild/openbsd-x64": "0.21.5",
        "@esbuild/sunos-x64": "0.21.5",
        "@esbuild/win32-arm64": "0.21.5",
        "@esbuild/win32-ia32": "0.21.5",
        "@esbuild/win32-x64": "0.21.5"
      }
    },
    "node_modules/escalade": {
      "version": "3.2.0",
      "resolved": "https://registry.npmjs.org/escalade/-/escalade-3.2.0.tgz",
      "integrity": "sha512-WUj2qlxaQtO4g6Pq5c29GTcWGDyd8itL8zTlipgECz3JesAiiOKotd8JU6otB3PACgG6xkJUyVhboMS+bje/jA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/fast-glob": {
      "version": "3.3.3",
      "resolved": "https://registry.npmjs.org/fast-glob/-/fast-glob-3.3.3.tgz",
      "integrity": "sha512-7MptL8U0cqcFdzIzwOTHoilX9x5BrNqye7Z/LuC7kCMRio1EMSyqRK3BEAUD7sXRq4iT4AzTVuZdhgQ2TCvYLg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@nodelib/fs.stat": "^2.0.2",
        "@nodelib/fs.walk": "^1.2.3",
        "glob-parent": "^5.1.2",
        "merge2": "^1.3.0",
        "micromatch": "^4.0.8"
      },
      "engines": {
        "node": ">=8.6.0"
      }
    },
    "node_modules/fast-glob/node_modules/glob-parent": {
      "version": "5.1.2",
      "resolved": "https://registry.npmjs.org/glob-parent/-/glob-parent-5.1.2.tgz",
      "integrity": "sha512-AOIgSQCepiJYwP3ARnGx+5VnTu2HBYdzbGP45eLw1vr3zB3vZLeyed1sC9hnbcOc9/SrMyM5RPQrkGz4aS9Zow==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "is-glob": "^4.0.1"
      },
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/fastq": {
      "version": "1.20.1",
      "resolved": "https://registry.npmjs.org/fastq/-/fastq-1.20.1.tgz",
      "integrity": "sha512-GGToxJ/w1x32s/D2EKND7kTil4n8OVk/9mycTc4VDza13lOvpUZTGX3mFSCtV9ksdGBVzvsyAVLM6mHFThxXxw==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "reusify": "^1.0.4"
      }
    },
    "node_modules/fill-range": {
      "version": "7.1.1",
      "resolved": "https://registry.npmjs.org/fill-range/-/fill-range-7.1.1.tgz",
      "integrity": "sha512-YsGpe3WHLK8ZYi4tWDg2Jy3ebRz2rXowDxnld4bkQB00cc/1Zw9AWnC0i9ztDJitivtQvaI9KaLyKrc+hBW0yg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "to-regex-range": "^5.0.1"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/follow-redirects": {
      "version": "1.16.0",
      "resolved": "https://registry.npmjs.org/follow-redirects/-/follow-redirects-1.16.0.tgz",
      "integrity": "sha512-y5rN/uOsadFT/JfYwhxRS5R7Qce+g3zG97+JrtFZlC9klX/W5hD7iiLzScI4nZqUS7DNUdhPgw4xI8W2LuXlUw==",
      "funding": [
        {
          "type": "individual",
          "url": "https://github.com/sponsors/RubenVerborgh"
        }
      ],
      "license": "MIT",
      "engines": {
        "node": ">=4.0"
      },
      "peerDependenciesMeta": {
        "debug": {
          "optional": true
        }
      }
    },
    "node_modules/form-data": {
      "version": "4.0.5",
      "resolved": "https://registry.npmjs.org/form-data/-/form-data-4.0.5.tgz",
      "integrity": "sha512-8RipRLol37bNs2bhoV67fiTEvdTrbMUYcFTiy3+wuuOnUog2QBHCZWXDRijWQfAkhBj2Uf5UnVaiWwA5vdd82w==",
      "license": "MIT",
      "dependencies": {
        "asynckit": "^0.4.0",
        "combined-stream": "^1.0.8",
        "es-set-tostringtag": "^2.1.0",
        "hasown": "^2.0.2",
        "mime-types": "^2.1.12"
      },
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/fraction.js": {
      "version": "5.3.4",
      "resolved": "https://registry.npmjs.org/fraction.js/-/fraction.js-5.3.4.tgz",
      "integrity": "sha512-1X1NTtiJphryn/uLQz3whtY6jK3fTqoE3ohKs0tT+Ujr1W59oopxmoEh7Lu5p6vBaPbgoM0bzveAW4Qi5RyWDQ==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": "*"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/rawify"
      }
    },
    "node_modules/fsevents": {
      "version": "2.3.3",
      "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz",
      "integrity": "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==",
      "dev": true,
      "hasInstallScript": true,
      "license": "MIT",
      "optional": true,
      "os": [
        "darwin"
      ],
      "engines": {
        "node": "^8.16.0 || ^10.6.0 || >=11.0.0"
      }
    },
    "node_modules/function-bind": {
      "version": "1.1.2",
      "resolved": "https://registry.npmjs.org/function-bind/-/function-bind-1.1.2.tgz",
      "integrity": "sha512-7XHNxH7qX9xG5mIwxkhumTox/MIRNcOgDrxWsMt2pAr23WHp6MrRlN7FBSFpCpr+oVO0F744iUgR82nJMfG2SA==",
      "license": "MIT",
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/gensync": {
      "version": "1.0.0-beta.2",
      "resolved": "https://registry.npmjs.org/gensync/-/gensync-1.0.0-beta.2.tgz",
      "integrity": "sha512-3hN7NaskYvMDLQY55gnW3NQ+mesEAepTqlg+VEbj7zzqEMBVNhzcGYYeqFo/TlYz6eQiFcp1HcsCZO+nGgS8zg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=6.9.0"
      }
    },
    "node_modules/get-intrinsic": {
      "version": "1.3.0",
      "resolved": "https://registry.npmjs.org/get-intrinsic/-/get-intrinsic-1.3.0.tgz",
      "integrity": "sha512-9fSjSaos/fRIVIp+xSJlE6lfwhES7LNtKaCBIamHsjr2na1BiABJPo0mOjjz8GJDURarmCPGqaiVg5mfjb98CQ==",
      "license": "MIT",
      "dependencies": {
        "call-bind-apply-helpers": "^1.0.2",
        "es-define-property": "^1.0.1",
        "es-errors": "^1.3.0",
        "es-object-atoms": "^1.1.1",
        "function-bind": "^1.1.2",
        "get-proto": "^1.0.1",
        "gopd": "^1.2.0",
        "has-symbols": "^1.1.0",
        "hasown": "^2.0.2",
        "math-intrinsics": "^1.1.0"
      },
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/get-proto": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/get-proto/-/get-proto-1.0.1.tgz",
      "integrity": "sha512-sTSfBjoXBp89JvIKIefqw7U2CCebsc74kiY6awiGogKtoSGbgjYE/G/+l9sF3MWFPNc9IcoOC4ODfKHfxFmp0g==",
      "license": "MIT",
      "dependencies": {
        "dunder-proto": "^1.0.1",
        "es-object-atoms": "^1.0.0"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/glob-parent": {
      "version": "6.0.2",
      "resolved": "https://registry.npmjs.org/glob-parent/-/glob-parent-6.0.2.tgz",
      "integrity": "sha512-XxwI8EOhVQgWp6iDL+3b0r86f4d6AX6zSU55HfB4ydCEuXLXc5FcYeOu+nnGftS4TEju/11rt4KJPTMgbfmv4A==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "is-glob": "^4.0.3"
      },
      "engines": {
        "node": ">=10.13.0"
      }
    },
    "node_modules/gopd": {
      "version": "1.2.0",
      "resolved": "https://registry.npmjs.org/gopd/-/gopd-1.2.0.tgz",
      "integrity": "sha512-ZUKRh6/kUFoAiTAtTYPZJ3hw9wNxx+BIBOijnlG9PnrJsCcSjs1wyyD6vJpaYtgnzDrKYRSqf3OO6Rfa93xsRg==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/has-symbols": {
      "version": "1.1.0",
      "resolved": "https://registry.npmjs.org/has-symbols/-/has-symbols-1.1.0.tgz",
      "integrity": "sha512-1cDNdwJ2Jaohmb3sg4OmKaMBwuC48sYni5HUw2DvsC8LjGTLK9h+eb1X6RyuOHe4hT0ULCW68iomhjUoKUqlPQ==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/has-tostringtag": {
      "version": "1.0.2",
      "resolved": "https://registry.npmjs.org/has-tostringtag/-/has-tostringtag-1.0.2.tgz",
      "integrity": "sha512-NqADB8VjPFLM2V0VvHUewwwsw0ZWBaIdgo+ieHtK3hasLz4qeCRjYcqfB6AQrBggRKppKF8L52/VqdVsO47Dlw==",
      "license": "MIT",
      "dependencies": {
        "has-symbols": "^1.0.3"
      },
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/hasown": {
      "version": "2.0.3",
      "resolved": "https://registry.npmjs.org/hasown/-/hasown-2.0.3.tgz",
      "integrity": "sha512-ej4AhfhfL2Q2zpMmLo7U1Uv9+PyhIZpgQLGT1F9miIGmiCJIoCgSmczFdrc97mWT4kVY72KA+WnnhJ5pghSvSg==",
      "license": "MIT",
      "dependencies": {
        "function-bind": "^1.1.2"
      },
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/https-proxy-agent": {
      "version": "5.0.1",
      "resolved": "https://registry.npmjs.org/https-proxy-agent/-/https-proxy-agent-5.0.1.tgz",
      "integrity": "sha512-dFcAjpTQFgoLMzC2VwU+C/CbS7uRL0lWmxDITmqm7C+7F0Odmj6s9l6alZc6AELXhrnggM2CeWSXHGOdX2YtwA==",
      "license": "MIT",
      "dependencies": {
        "agent-base": "6",
        "debug": "4"
      },
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/is-binary-path": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/is-binary-path/-/is-binary-path-2.1.0.tgz",
      "integrity": "sha512-ZMERYes6pDydyuGidse7OsHxtbI7WVeUEozgR/g7rd0xUimYNlvZRE/K2MgZTjWy725IfelLeVcEM97mmtRGXw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "binary-extensions": "^2.0.0"
      },
      "engines": {
        "node": ">=8"
      }
    },
    "node_modules/is-core-module": {
      "version": "2.16.2",
      "resolved": "https://registry.npmjs.org/is-core-module/-/is-core-module-2.16.2.tgz",
      "integrity": "sha512-evOr8xfXKxE6qSR0hSXL2r3sd7ALj8+7jQEUvPYcm5sgZFdJ+AYzT6yNmJenvIYQBgIGwfwz08sL8zoL7yq2BA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "hasown": "^2.0.3"
      },
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/is-extglob": {
      "version": "2.1.1",
      "resolved": "https://registry.npmjs.org/is-extglob/-/is-extglob-2.1.1.tgz",
      "integrity": "sha512-SbKbANkN603Vi4jEZv49LeVJMn4yGwsbzZworEoyEiutsN3nJYdbO36zfhGJ6QEDpOZIFkDtnq5JRxmvl3jsoQ==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/is-glob": {
      "version": "4.0.3",
      "resolved": "https://registry.npmjs.org/is-glob/-/is-glob-4.0.3.tgz",
      "integrity": "sha512-xelSayHH36ZgE7ZWhli7pW34hNbNl8Ojv5KVmkJD4hBdD3th8Tfk9vYasLM+mXWOZhFkgZfxhLSnrwRr4elSSg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "is-extglob": "^2.1.1"
      },
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/is-number": {
      "version": "7.0.0",
      "resolved": "https://registry.npmjs.org/is-number/-/is-number-7.0.0.tgz",
      "integrity": "sha512-41Cifkg6e8TylSpdtTpeLVMqvSBEVzTttHvERD741+pnZ8ANv0004MRL43QKPDlK9cGvNp6NZWZUBlbGXYxxng==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.12.0"
      }
    },
    "node_modules/jiti": {
      "version": "1.21.7",
      "resolved": "https://registry.npmjs.org/jiti/-/jiti-1.21.7.tgz",
      "integrity": "sha512-/imKNG4EbWNrVjoNC/1H5/9GFy+tqjGBHCaSsN+P2RnPqjsLmv6UD3Ej+Kj8nBWaRAwyk7kK5ZUc+OEatnTR3A==",
      "dev": true,
      "license": "MIT",
      "bin": {
        "jiti": "bin/jiti.js"
      }
    },
    "node_modules/js-tokens": {
      "version": "4.0.0",
      "resolved": "https://registry.npmjs.org/js-tokens/-/js-tokens-4.0.0.tgz",
      "integrity": "sha512-RdJUflcE3cUzKiMqQgsCu06FPu9UdIJO0beYbPhHN4k6apgJtifcoCtT9bcxOpYBtpD2kCM6Sbzg4CausW/PKQ==",
      "license": "MIT"
    },
    "node_modules/js-yaml": {
      "version": "4.1.1",
      "resolved": "https://registry.npmjs.org/js-yaml/-/js-yaml-4.1.1.tgz",
      "integrity": "sha512-qQKT4zQxXl8lLwBtHMWwaTcGfFOZviOJet3Oy/xmGk2gZH677CJM9EvtfdSkgWcATZhj/55JZ0rmy3myCT5lsA==",
      "license": "MIT",
      "dependencies": {
        "argparse": "^2.0.1"
      },
      "bin": {
        "js-yaml": "bin/js-yaml.js"
      }
    },
    "node_modules/jsesc": {
      "version": "3.1.0",
      "resolved": "https://registry.npmjs.org/jsesc/-/jsesc-3.1.0.tgz",
      "integrity": "sha512-/sM3dO2FOzXjKQhJuo0Q173wf2KOo8t4I8vHy6lF9poUp7bKT0/NHE8fPX23PwfhnykfqnC2xRxOnVw5XuGIaA==",
      "dev": true,
      "license": "MIT",
      "bin": {
        "jsesc": "bin/jsesc"
      },
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/json5": {
      "version": "2.2.3",
      "resolved": "https://registry.npmjs.org/json5/-/json5-2.2.3.tgz",
      "integrity": "sha512-XmOWe7eyHYH14cLdVPoyg+GOH3rYX++KpzrylJwSW98t3Nk+U8XOl8FWKOgwtzdb8lXGf6zYwDUzeHMWfxasyg==",
      "dev": true,
      "license": "MIT",
      "bin": {
        "json5": "lib/cli.js"
      },
      "engines": {
        "node": ">=6"
      }
    },
    "node_modules/lilconfig": {
      "version": "3.1.3",
      "resolved": "https://registry.npmjs.org/lilconfig/-/lilconfig-3.1.3.tgz",
      "integrity": "sha512-/vlFKAoH5Cgt3Ie+JLhRbwOsCQePABiU3tJ1egGvyQ+33R/vcwM2Zl2QR/LzjsBeItPt3oSVXapn+m4nQDvpzw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=14"
      },
      "funding": {
        "url": "https://github.com/sponsors/antonk52"
      }
    },
    "node_modules/lines-and-columns": {
      "version": "1.2.4",
      "resolved": "https://registry.npmjs.org/lines-and-columns/-/lines-and-columns-1.2.4.tgz",
      "integrity": "sha512-7ylylesZQ/PV29jhEDl3Ufjo6ZX7gCqJr5F7PKrqc93v7fzSymt1BpwEU8nAUXs8qzzvqhbjhK5QZg6Mt/HkBg==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/loose-envify": {
      "version": "1.4.0",
      "resolved": "https://registry.npmjs.org/loose-envify/-/loose-envify-1.4.0.tgz",
      "integrity": "sha512-lyuxPGr/Wfhrlem2CL/UcnUc1zcqKAImBDzukY7Y5F/yQiNdko6+fRLevlw1HgMySw7f611UIY408EtxRSoK3Q==",
      "license": "MIT",
      "dependencies": {
        "js-tokens": "^3.0.0 || ^4.0.0"
      },
      "bin": {
        "loose-envify": "cli.js"
      }
    },
    "node_modules/lru-cache": {
      "version": "5.1.1",
      "resolved": "https://registry.npmjs.org/lru-cache/-/lru-cache-5.1.1.tgz",
      "integrity": "sha512-KpNARQA3Iwv+jTA0utUVVbrh+Jlrr1Fv0e56GGzAFOXN7dk/FviaDW8LHmK52DlcH4WP2n6gI8vN1aesBFgo9w==",
      "dev": true,
      "license": "ISC",
      "dependencies": {
        "yallist": "^3.0.2"
      }
    },
    "node_modules/lucide-react": {
      "version": "0.453.0",
      "resolved": "https://registry.npmjs.org/lucide-react/-/lucide-react-0.453.0.tgz",
      "integrity": "sha512-kL+RGZCcJi9BvJtzg2kshO192Ddy9hv3ij+cPrVPWSRzgCWCVazoQJxOjAwgK53NomL07HB7GPHW120FimjNhQ==",
      "license": "ISC",
      "peerDependencies": {
        "react": "^16.5.1 || ^17.0.0 || ^18.0.0 || ^19.0.0-rc"
      }
    },
    "node_modules/marked": {
      "version": "18.0.4",
      "resolved": "https://registry.npmjs.org/marked/-/marked-18.0.4.tgz",
      "integrity": "sha512-c/BTaKzg0G6ezQx97DAkYU7k0HM6ys0FqYeKBL6hlBByZwy+ycA1+f0vDdjMHKKeEjdgkx0GOv9Il6D+85cOqA==",
      "license": "MIT",
      "bin": {
        "marked": "bin/marked.js"
      },
      "engines": {
        "node": ">= 20"
      }
    },
    "node_modules/math-intrinsics": {
      "version": "1.1.0",
      "resolved": "https://registry.npmjs.org/math-intrinsics/-/math-intrinsics-1.1.0.tgz",
      "integrity": "sha512-/IXtbwEk5HTPyEwyKX6hGkYXxM9nbj64B+ilVJnC/R6B0pH5G4V3b0pVbL7DBj4tkhBAppbQUlf6F6Xl9LHu1g==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      }
    },
    "node_modules/merge2": {
      "version": "1.4.1",
      "resolved": "https://registry.npmjs.org/merge2/-/merge2-1.4.1.tgz",
      "integrity": "sha512-8q7VEgMJW4J8tcfVPy8g09NcQwZdbwFEqhe/WZkoIzjn/3TGDwtOCYtXGxA3O8tPzpczCCDgv+P2P5y00ZJOOg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 8"
      }
    },
    "node_modules/micromatch": {
      "version": "4.0.8",
      "resolved": "https://registry.npmjs.org/micromatch/-/micromatch-4.0.8.tgz",
      "integrity": "sha512-PXwfBhYu0hBCPw8Dn0E+WDYb7af3dSLVWKi3HGv84IdF4TyFoC0ysxFd0Goxw7nSv4T/PzEJQxsYsEiFCKo2BA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "braces": "^3.0.3",
        "picomatch": "^2.3.1"
      },
      "engines": {
        "node": ">=8.6"
      }
    },
    "node_modules/mime-db": {
      "version": "1.52.0",
      "resolved": "https://registry.npmjs.org/mime-db/-/mime-db-1.52.0.tgz",
      "integrity": "sha512-sPU4uV7dYlvtWJxwwxHD0PuihVNiE7TyAbQ5SWxDCB9mUYvOgroQOwYQQOKPJ8CIbE+1ETVlOoK1UC2nU3gYvg==",
      "license": "MIT",
      "engines": {
        "node": ">= 0.6"
      }
    },
    "node_modules/mime-types": {
      "version": "2.1.35",
      "resolved": "https://registry.npmjs.org/mime-types/-/mime-types-2.1.35.tgz",
      "integrity": "sha512-ZDY+bPm5zTTF+YpCrAU9nK0UgICYPT0QtT1NZWFv4s++TNkcgVaT0g6+4R2uI4MjQjzysHB1zxuWL50hzaeXiw==",
      "license": "MIT",
      "dependencies": {
        "mime-db": "1.52.0"
      },
      "engines": {
        "node": ">= 0.6"
      }
    },
    "node_modules/monaco-editor": {
      "version": "0.55.1",
      "resolved": "https://registry.npmjs.org/monaco-editor/-/monaco-editor-0.55.1.tgz",
      "integrity": "sha512-jz4x+TJNFHwHtwuV9vA9rMujcZRb0CEilTEwG2rRSpe/A7Jdkuj8xPKttCgOh+v/lkHy7HsZ64oj+q3xoAFl9A==",
      "license": "MIT",
      "peer": true,
      "dependencies": {
        "dompurify": "3.2.7",
        "marked": "14.0.0"
      }
    },
    "node_modules/monaco-editor/node_modules/dompurify": {
      "version": "3.2.7",
      "resolved": "https://registry.npmjs.org/dompurify/-/dompurify-3.2.7.tgz",
      "integrity": "sha512-WhL/YuveyGXJaerVlMYGWhvQswa7myDG17P7Vu65EWC05o8vfeNbvNf4d/BOvH99+ZW+LlQsc1GDKMa1vNK6dw==",
      "license": "(MPL-2.0 OR Apache-2.0)",
      "peer": true,
      "optionalDependencies": {
        "@types/trusted-types": "^2.0.7"
      }
    },
    "node_modules/monaco-editor/node_modules/marked": {
      "version": "14.0.0",
      "resolved": "https://registry.npmjs.org/marked/-/marked-14.0.0.tgz",
      "integrity": "sha512-uIj4+faQ+MgHgwUW1l2PsPglZLOLOT1uErt06dAPtx2kjteLAkbsd/0FiYg/MGS+i7ZKLb7w2WClxHkzOOuryQ==",
      "license": "MIT",
      "peer": true,
      "bin": {
        "marked": "bin/marked.js"
      },
      "engines": {
        "node": ">= 18"
      }
    },
    "node_modules/ms": {
      "version": "2.1.3",
      "resolved": "https://registry.npmjs.org/ms/-/ms-2.1.3.tgz",
      "integrity": "sha512-6FlzubTLZG3J2a/NVCAleEhjzq5oxgHyaCU9yYXvcLsvoVaHJq/s5xXI6/XXP6tz7R9xAOtHnSO/tXtF3WRTlA==",
      "license": "MIT"
    },
    "node_modules/mz": {
      "version": "2.7.0",
      "resolved": "https://registry.npmjs.org/mz/-/mz-2.7.0.tgz",
      "integrity": "sha512-z81GNO7nnYMEhrGh9LeymoE4+Yr0Wn5McHIZMK5cfQCl+NDX08sCZgUc9/6MHni9IWuFLm1Z3HTCXu2z9fN62Q==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "any-promise": "^1.0.0",
        "object-assign": "^4.0.1",
        "thenify-all": "^1.0.0"
      }
    },
    "node_modules/nanoid": {
      "version": "3.3.12",
      "resolved": "https://registry.npmjs.org/nanoid/-/nanoid-3.3.12.tgz",
      "integrity": "sha512-ZB9RH/39qpq5Vu6Y+NmUaFhQR6pp+M2Xt76XBnEwDaGcVAqhlvxrl3B2bKS5D3NH3QR76v3aSrKaF/Kiy7lEtQ==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "bin": {
        "nanoid": "bin/nanoid.cjs"
      },
      "engines": {
        "node": "^10 || ^12 || ^13.7 || ^14 || >=15.0.1"
      }
    },
    "node_modules/node-releases": {
      "version": "2.0.45",
      "resolved": "https://registry.npmjs.org/node-releases/-/node-releases-2.0.45.tgz",
      "integrity": "sha512-iIbHXV9eBB2nB0wa7oTsrrXq+qQt+9SIlx9AX3T96YgobtEQfis5n6TJ6vV+3QP8DwdriEAcGhARaFCu37peBg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=18"
      }
    },
    "node_modules/normalize-path": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/normalize-path/-/normalize-path-3.0.0.tgz",
      "integrity": "sha512-6eZs5Ls3WtCisHWp9S2GUy8dqkpGi4BVSz3GaqiE6ezub0512ESztXUwUB6C6IKbQkY2Pnb/mD4WYojCRwcwLA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/object-assign": {
      "version": "4.1.1",
      "resolved": "https://registry.npmjs.org/object-assign/-/object-assign-4.1.1.tgz",
      "integrity": "sha512-rJgTQnkUnH1sFw8yT6VSU3zD3sWmu6sZhIseY8VX+GRu3P6F7Fu+JNDoXfklElbLJSnc3FUQHVe4cU5hj+BcUg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/object-hash": {
      "version": "3.0.0",
      "resolved": "https://registry.npmjs.org/object-hash/-/object-hash-3.0.0.tgz",
      "integrity": "sha512-RSn9F68PjH9HqtltsSnqYC1XXoWe9Bju5+213R98cNGttag9q9yAOTzdbsqvIa7aNm5WffBZFpWYr2aWrklWAw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/path-parse": {
      "version": "1.0.7",
      "resolved": "https://registry.npmjs.org/path-parse/-/path-parse-1.0.7.tgz",
      "integrity": "sha512-LDJzPVEEEPR+y48z93A0Ed0yXb8pAByGWo/k5YYdYgpY2/2EsOsksJrq7lOHxryrVOn1ejG6oAp8ahvOIQD8sw==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/picocolors": {
      "version": "1.1.1",
      "resolved": "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz",
      "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==",
      "dev": true,
      "license": "ISC"
    },
    "node_modules/picomatch": {
      "version": "2.3.2",
      "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-2.3.2.tgz",
      "integrity": "sha512-V7+vQEJ06Z+c5tSye8S+nHUfI51xoXIXjHQ99cQtKUkQqqO1kO/KCJUfZXuB47h/YBlDhah2H3hdUGXn8ie0oA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=8.6"
      },
      "funding": {
        "url": "https://github.com/sponsors/jonschlinkert"
      }
    },
    "node_modules/pify": {
      "version": "2.3.0",
      "resolved": "https://registry.npmjs.org/pify/-/pify-2.3.0.tgz",
      "integrity": "sha512-udgsAY+fTnvv7kI7aaxbqwWNb0AHiB0qBO89PZKPkoTmGOgdbrHDKD+0B2X4uTfJ/FT1R09r9gTsjUjNJotuog==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/pirates": {
      "version": "4.0.7",
      "resolved": "https://registry.npmjs.org/pirates/-/pirates-4.0.7.tgz",
      "integrity": "sha512-TfySrs/5nm8fQJDcBDuUng3VOUKsd7S+zqvbOTiGXHfxX4wK31ard+hoNuvkicM/2YFzlpDgABOevKSsB4G/FA==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 6"
      }
    },
    "node_modules/postcss": {
      "version": "8.5.15",
      "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.5.15.tgz",
      "integrity": "sha512-FfR8sjd4em2T6fb3I2MwAJU7HWVMr9zba+enmQeeWFfCbm+UOC/0X4DS8XtpUTMwWMGbjKYP7xjfNekzyGmB3A==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/postcss"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "nanoid": "^3.3.12",
        "picocolors": "^1.1.1",
        "source-map-js": "^1.2.1"
      },
      "engines": {
        "node": "^10 || ^12 || >=14"
      }
    },
    "node_modules/postcss-import": {
      "version": "15.1.0",
      "resolved": "https://registry.npmjs.org/postcss-import/-/postcss-import-15.1.0.tgz",
      "integrity": "sha512-hpr+J05B2FVYUAXHeK1YyI267J/dDDhMU6B6civm8hSY1jYJnBXxzKDKDswzJmtLHryrjhnDjqqp/49t8FALew==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "postcss-value-parser": "^4.0.0",
        "read-cache": "^1.0.0",
        "resolve": "^1.1.7"
      },
      "engines": {
        "node": ">=14.0.0"
      },
      "peerDependencies": {
        "postcss": "^8.0.0"
      }
    },
    "node_modules/postcss-js": {
      "version": "4.1.0",
      "resolved": "https://registry.npmjs.org/postcss-js/-/postcss-js-4.1.0.tgz",
      "integrity": "sha512-oIAOTqgIo7q2EOwbhb8UalYePMvYoIeRY2YKntdpFQXNosSu3vLrniGgmH9OKs/qAkfoj5oB3le/7mINW1LCfw==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "camelcase-css": "^2.0.1"
      },
      "engines": {
        "node": "^12 || ^14 || >= 16"
      },
      "peerDependencies": {
        "postcss": "^8.4.21"
      }
    },
    "node_modules/postcss-load-config": {
      "version": "6.0.1",
      "resolved": "https://registry.npmjs.org/postcss-load-config/-/postcss-load-config-6.0.1.tgz",
      "integrity": "sha512-oPtTM4oerL+UXmx+93ytZVN82RrlY/wPUV8IeDxFrzIjXOLF1pN+EmKPLbubvKHT2HC20xXsCAH2Z+CKV6Oz/g==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "lilconfig": "^3.1.1"
      },
      "engines": {
        "node": ">= 18"
      },
      "peerDependencies": {
        "jiti": ">=1.21.0",
        "postcss": ">=8.0.9",
        "tsx": "^4.8.1",
        "yaml": "^2.4.2"
      },
      "peerDependenciesMeta": {
        "jiti": {
          "optional": true
        },
        "postcss": {
          "optional": true
        },
        "tsx": {
          "optional": true
        },
        "yaml": {
          "optional": true
        }
      }
    },
    "node_modules/postcss-nested": {
      "version": "6.2.0",
      "resolved": "https://registry.npmjs.org/postcss-nested/-/postcss-nested-6.2.0.tgz",
      "integrity": "sha512-HQbt28KulC5AJzG+cZtj9kvKB93CFCdLvog1WFLf1D+xmMvPGlBstkpTEZfK5+AN9hfJocyBFCNiqyS48bpgzQ==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/postcss/"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "postcss-selector-parser": "^6.1.1"
      },
      "engines": {
        "node": ">=12.0"
      },
      "peerDependencies": {
        "postcss": "^8.2.14"
      }
    },
    "node_modules/postcss-selector-parser": {
      "version": "6.1.2",
      "resolved": "https://registry.npmjs.org/postcss-selector-parser/-/postcss-selector-parser-6.1.2.tgz",
      "integrity": "sha512-Q8qQfPiZ+THO/3ZrOrO0cJJKfpYCagtMUkXbnEfmgUjwXg6z/WBeOyS9APBBPCTSiDV+s4SwQGu8yFsiMRIudg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "cssesc": "^3.0.0",
        "util-deprecate": "^1.0.2"
      },
      "engines": {
        "node": ">=4"
      }
    },
    "node_modules/postcss-value-parser": {
      "version": "4.2.0",
      "resolved": "https://registry.npmjs.org/postcss-value-parser/-/postcss-value-parser-4.2.0.tgz",
      "integrity": "sha512-1NNCs6uurfkVbeXG4S8JFT9t19m45ICnif8zWLd5oPSZ50QnwMfK+H3jv408d4jw/7Bttv5axS5IiHoLaVNHeQ==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/proxy-from-env": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/proxy-from-env/-/proxy-from-env-2.1.0.tgz",
      "integrity": "sha512-cJ+oHTW1VAEa8cJslgmUZrc+sjRKgAKl3Zyse6+PV38hZe/V6Z14TbCuXcan9F9ghlz4QrFr2c92TNF82UkYHA==",
      "license": "MIT",
      "engines": {
        "node": ">=10"
      }
    },
    "node_modules/queue-microtask": {
      "version": "1.2.3",
      "resolved": "https://registry.npmjs.org/queue-microtask/-/queue-microtask-1.2.3.tgz",
      "integrity": "sha512-NuaNSa6flKT5JaSYQzJok04JzTL1CA6aGhv5rfLW3PgqA+M2ChpZQnAC8h8i4ZFkBS8X5RqkDBHA7r4hej3K9A==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/feross"
        },
        {
          "type": "patreon",
          "url": "https://www.patreon.com/feross"
        },
        {
          "type": "consulting",
          "url": "https://feross.org/support"
        }
      ],
      "license": "MIT"
    },
    "node_modules/react": {
      "version": "18.3.1",
      "resolved": "https://registry.npmjs.org/react/-/react-18.3.1.tgz",
      "integrity": "sha512-wS+hAgJShR0KhEvPJArfuPVN1+Hz1t0Y6n5jLrGQbkb4urgPE/0Rve+1kMB1v/oWgHgm4WIcV+i7F2pTVj+2iQ==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0"
      },
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/react-dom": {
      "version": "18.3.1",
      "resolved": "https://registry.npmjs.org/react-dom/-/react-dom-18.3.1.tgz",
      "integrity": "sha512-5m4nQKp+rZRb09LNH59GM4BxTh9251/ylbKIbpe7TpGxfJ+9kv6BLkLBXIjjspbgbnIBNqlI23tRnTWT0snUIw==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0",
        "scheduler": "^0.23.2"
      },
      "peerDependencies": {
        "react": "^18.3.1"
      }
    },
    "node_modules/react-refresh": {
      "version": "0.17.0",
      "resolved": "https://registry.npmjs.org/react-refresh/-/react-refresh-0.17.0.tgz",
      "integrity": "sha512-z6F7K9bV85EfseRCp2bzrpyQ0Gkw1uLoCel9XBVWPg/TjRj94SkJzUTGfOa4bs7iJvBWtQG0Wq7wnI0syw3EBQ==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/reactflow": {
      "version": "11.11.4",
      "resolved": "https://registry.npmjs.org/reactflow/-/reactflow-11.11.4.tgz",
      "integrity": "sha512-70FOtJkUWH3BAOsN+LU9lCrKoKbtOPnz2uq0CV2PLdNSwxTXOhCbsZr50GmZ+Rtw3jx8Uv7/vBFtCGixLfd4Og==",
      "license": "MIT",
      "dependencies": {
        "@reactflow/background": "11.3.14",
        "@reactflow/controls": "11.2.14",
        "@reactflow/core": "11.11.4",
        "@reactflow/minimap": "11.7.14",
        "@reactflow/node-resizer": "2.2.14",
        "@reactflow/node-toolbar": "1.3.14"
      },
      "peerDependencies": {
        "react": ">=17",
        "react-dom": ">=17"
      }
    },
    "node_modules/read-cache": {
      "version": "1.0.0",
      "resolved": "https://registry.npmjs.org/read-cache/-/read-cache-1.0.0.tgz",
      "integrity": "sha512-Owdv/Ft7IjOgm/i0xvNDZ1LrRANRfew4b2prF3OWMQLxLfu3bS8FVhCsrSCMK4lR56Y9ya+AThoTpDCTxCmpRA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "pify": "^2.3.0"
      }
    },
    "node_modules/readdirp": {
      "version": "3.6.0",
      "resolved": "https://registry.npmjs.org/readdirp/-/readdirp-3.6.0.tgz",
      "integrity": "sha512-hOS089on8RduqdbhvQ5Z37A0ESjsqz6qnRcffsMU3495FuTdqSm+7bhJ29JvIOsBDEEnan5DPu9t3To9VRlMzA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "picomatch": "^2.2.1"
      },
      "engines": {
        "node": ">=8.10.0"
      }
    },
    "node_modules/resolve": {
      "version": "1.22.12",
      "resolved": "https://registry.npmjs.org/resolve/-/resolve-1.22.12.tgz",
      "integrity": "sha512-TyeJ1zif53BPfHootBGwPRYT1RUt6oGWsaQr8UyZW/eAm9bKoijtvruSDEmZHm92CwS9nj7/fWttqPCgzep8CA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "es-errors": "^1.3.0",
        "is-core-module": "^2.16.1",
        "path-parse": "^1.0.7",
        "supports-preserve-symlinks-flag": "^1.0.0"
      },
      "bin": {
        "resolve": "bin/resolve"
      },
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/reusify": {
      "version": "1.1.0",
      "resolved": "https://registry.npmjs.org/reusify/-/reusify-1.1.0.tgz",
      "integrity": "sha512-g6QUff04oZpHs0eG5p83rFLhHeV00ug/Yf9nZM6fLeUrPguBTkTQOdpAWWspMh55TZfVQDPaN3NQJfbVRAxdIw==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "iojs": ">=1.0.0",
        "node": ">=0.10.0"
      }
    },
    "node_modules/rollup": {
      "version": "4.60.4",
      "resolved": "https://registry.npmjs.org/rollup/-/rollup-4.60.4.tgz",
      "integrity": "sha512-WHeFSbZYsPu3+bLoNRUuAO+wavNlocOPf3wSHTP7hcFKVnJeWsYlCDbr3mTS14FCizf9ccIxXA8sGL8zKeQN3g==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@types/estree": "1.0.8"
      },
      "bin": {
        "rollup": "dist/bin/rollup"
      },
      "engines": {
        "node": ">=18.0.0",
        "npm": ">=8.0.0"
      },
      "optionalDependencies": {
        "@rollup/rollup-android-arm-eabi": "4.60.4",
        "@rollup/rollup-android-arm64": "4.60.4",
        "@rollup/rollup-darwin-arm64": "4.60.4",
        "@rollup/rollup-darwin-x64": "4.60.4",
        "@rollup/rollup-freebsd-arm64": "4.60.4",
        "@rollup/rollup-freebsd-x64": "4.60.4",
        "@rollup/rollup-linux-arm-gnueabihf": "4.60.4",
        "@rollup/rollup-linux-arm-musleabihf": "4.60.4",
        "@rollup/rollup-linux-arm64-gnu": "4.60.4",
        "@rollup/rollup-linux-arm64-musl": "4.60.4",
        "@rollup/rollup-linux-loong64-gnu": "4.60.4",
        "@rollup/rollup-linux-loong64-musl": "4.60.4",
        "@rollup/rollup-linux-ppc64-gnu": "4.60.4",
        "@rollup/rollup-linux-ppc64-musl": "4.60.4",
        "@rollup/rollup-linux-riscv64-gnu": "4.60.4",
        "@rollup/rollup-linux-riscv64-musl": "4.60.4",
        "@rollup/rollup-linux-s390x-gnu": "4.60.4",
        "@rollup/rollup-linux-x64-gnu": "4.60.4",
        "@rollup/rollup-linux-x64-musl": "4.60.4",
        "@rollup/rollup-openbsd-x64": "4.60.4",
        "@rollup/rollup-openharmony-arm64": "4.60.4",
        "@rollup/rollup-win32-arm64-msvc": "4.60.4",
        "@rollup/rollup-win32-ia32-msvc": "4.60.4",
        "@rollup/rollup-win32-x64-gnu": "4.60.4",
        "@rollup/rollup-win32-x64-msvc": "4.60.4",
        "fsevents": "~2.3.2"
      }
    },
    "node_modules/run-parallel": {
      "version": "1.2.0",
      "resolved": "https://registry.npmjs.org/run-parallel/-/run-parallel-1.2.0.tgz",
      "integrity": "sha512-5l4VyZR86LZ/lDxZTR6jqL8AFE2S0IFLMP26AbjsLVADxHdhB/c0GUsH+y39UfCi3dzz8OlQuPmnaJOMoDHQBA==",
      "dev": true,
      "funding": [
        {
          "type": "github",
          "url": "https://github.com/sponsors/feross"
        },
        {
          "type": "patreon",
          "url": "https://www.patreon.com/feross"
        },
        {
          "type": "consulting",
          "url": "https://feross.org/support"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "queue-microtask": "^1.2.2"
      }
    },
    "node_modules/scheduler": {
      "version": "0.23.2",
      "resolved": "https://registry.npmjs.org/scheduler/-/scheduler-0.23.2.tgz",
      "integrity": "sha512-UOShsPwz7NrMUqhR6t0hWjFduvOzbtv7toDH1/hIrfRNIDBnnBWd0CwJTGvTpngVlmwGCdP9/Zl/tVrDqcuYzQ==",
      "license": "MIT",
      "dependencies": {
        "loose-envify": "^1.1.0"
      }
    },
    "node_modules/semver": {
      "version": "6.3.1",
      "resolved": "https://registry.npmjs.org/semver/-/semver-6.3.1.tgz",
      "integrity": "sha512-BR7VvDCVHO+q2xBEWskxS6DJE1qRnb7DxzUrogb71CWoSficBxYsiAGd+Kl0mmq/MprG9yArRkyrQxTO6XjMzA==",
      "dev": true,
      "license": "ISC",
      "bin": {
        "semver": "bin/semver.js"
      }
    },
    "node_modules/source-map-js": {
      "version": "1.2.1",
      "resolved": "https://registry.npmjs.org/source-map-js/-/source-map-js-1.2.1.tgz",
      "integrity": "sha512-UXWMKhLOwVKb728IUtQPXxfYU+usdybtUrK/8uGE8CQMvrhOpwvzDBwj0QhSL7MQc7vIsISBG8VQ8+IDQxpfQA==",
      "dev": true,
      "license": "BSD-3-Clause",
      "engines": {
        "node": ">=0.10.0"
      }
    },
    "node_modules/state-local": {
      "version": "1.0.7",
      "resolved": "https://registry.npmjs.org/state-local/-/state-local-1.0.7.tgz",
      "integrity": "sha512-HTEHMNieakEnoe33shBYcZ7NX83ACUjCu8c40iOGEZsngj9zRnkqS9j1pqQPXwobB0ZcVTk27REb7COQ0UR59w==",
      "license": "MIT"
    },
    "node_modules/sucrase": {
      "version": "3.35.1",
      "resolved": "https://registry.npmjs.org/sucrase/-/sucrase-3.35.1.tgz",
      "integrity": "sha512-DhuTmvZWux4H1UOnWMB3sk0sbaCVOoQZjv8u1rDoTV0HTdGem9hkAZtl4JZy8P2z4Bg0nT+YMeOFyVr4zcG5Tw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@jridgewell/gen-mapping": "^0.3.2",
        "commander": "^4.0.0",
        "lines-and-columns": "^1.1.6",
        "mz": "^2.7.0",
        "pirates": "^4.0.1",
        "tinyglobby": "^0.2.11",
        "ts-interface-checker": "^0.1.9"
      },
      "bin": {
        "sucrase": "bin/sucrase",
        "sucrase-node": "bin/sucrase-node"
      },
      "engines": {
        "node": ">=16 || 14 >=14.17"
      }
    },
    "node_modules/supports-preserve-symlinks-flag": {
      "version": "1.0.0",
      "resolved": "https://registry.npmjs.org/supports-preserve-symlinks-flag/-/supports-preserve-symlinks-flag-1.0.0.tgz",
      "integrity": "sha512-ot0WnXS9fgdkgIcePe6RHNk1WA8+muPa6cSjeR3V8K27q9BB1rTE3R1p7Hv0z1ZyAc8s6Vvv8DIyWf681MAt0w==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">= 0.4"
      },
      "funding": {
        "url": "https://github.com/sponsors/ljharb"
      }
    },
    "node_modules/tailwind-merge": {
      "version": "2.6.1",
      "resolved": "https://registry.npmjs.org/tailwind-merge/-/tailwind-merge-2.6.1.tgz",
      "integrity": "sha512-Oo6tHdpZsGpkKG88HJ8RR1rg/RdnEkQEfMoEk2x1XRI3F1AxeU+ijRXpiVUF4UbLfcxxRGw6TbUINKYdWVsQTQ==",
      "license": "MIT",
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/dcastil"
      }
    },
    "node_modules/tailwindcss": {
      "version": "3.4.19",
      "resolved": "https://registry.npmjs.org/tailwindcss/-/tailwindcss-3.4.19.tgz",
      "integrity": "sha512-3ofp+LL8E+pK/JuPLPggVAIaEuhvIz4qNcf3nA1Xn2o/7fb7s/TYpHhwGDv1ZU3PkBluUVaF8PyCHcm48cKLWQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "@alloc/quick-lru": "^5.2.0",
        "arg": "^5.0.2",
        "chokidar": "^3.6.0",
        "didyoumean": "^1.2.2",
        "dlv": "^1.1.3",
        "fast-glob": "^3.3.2",
        "glob-parent": "^6.0.2",
        "is-glob": "^4.0.3",
        "jiti": "^1.21.7",
        "lilconfig": "^3.1.3",
        "micromatch": "^4.0.8",
        "normalize-path": "^3.0.0",
        "object-hash": "^3.0.0",
        "picocolors": "^1.1.1",
        "postcss": "^8.4.47",
        "postcss-import": "^15.1.0",
        "postcss-js": "^4.0.1",
        "postcss-load-config": "^4.0.2 || ^5.0 || ^6.0",
        "postcss-nested": "^6.2.0",
        "postcss-selector-parser": "^6.1.2",
        "resolve": "^1.22.8",
        "sucrase": "^3.35.0"
      },
      "bin": {
        "tailwind": "lib/cli.js",
        "tailwindcss": "lib/cli.js"
      },
      "engines": {
        "node": ">=14.0.0"
      }
    },
    "node_modules/thenify": {
      "version": "3.3.1",
      "resolved": "https://registry.npmjs.org/thenify/-/thenify-3.3.1.tgz",
      "integrity": "sha512-RVZSIV5IG10Hk3enotrhvz0T9em6cyHBLkH/YAZuKqd8hRkKhSfCGIcP2KUY0EPxndzANBmNllzWPwak+bheSw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "any-promise": "^1.0.0"
      }
    },
    "node_modules/thenify-all": {
      "version": "1.6.0",
      "resolved": "https://registry.npmjs.org/thenify-all/-/thenify-all-1.6.0.tgz",
      "integrity": "sha512-RNxQH/qI8/t3thXJDwcstUO4zeqo64+Uy/+sNVRBx4Xn2OX+OZ9oP+iJnNFqplFra2ZUVeKCSa2oVWi3T4uVmA==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "thenify": ">= 3.1.0 < 4"
      },
      "engines": {
        "node": ">=0.8"
      }
    },
    "node_modules/tinyglobby": {
      "version": "0.2.16",
      "resolved": "https://registry.npmjs.org/tinyglobby/-/tinyglobby-0.2.16.tgz",
      "integrity": "sha512-pn99VhoACYR8nFHhxqix+uvsbXineAasWm5ojXoN8xEwK5Kd3/TrhNn1wByuD52UxWRLy8pu+kRMniEi6Eq9Zg==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "fdir": "^6.5.0",
        "picomatch": "^4.0.4"
      },
      "engines": {
        "node": ">=12.0.0"
      },
      "funding": {
        "url": "https://github.com/sponsors/SuperchupuDev"
      }
    },
    "node_modules/tinyglobby/node_modules/fdir": {
      "version": "6.5.0",
      "resolved": "https://registry.npmjs.org/fdir/-/fdir-6.5.0.tgz",
      "integrity": "sha512-tIbYtZbucOs0BRGqPJkshJUYdL+SDH7dVM8gjy+ERp3WAUjLEFJE+02kanyHtwjWOnwrKYBiwAmM0p4kLJAnXg==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=12.0.0"
      },
      "peerDependencies": {
        "picomatch": "^3 || ^4"
      },
      "peerDependenciesMeta": {
        "picomatch": {
          "optional": true
        }
      }
    },
    "node_modules/tinyglobby/node_modules/picomatch": {
      "version": "4.0.4",
      "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-4.0.4.tgz",
      "integrity": "sha512-QP88BAKvMam/3NxH6vj2o21R6MjxZUAd6nlwAS/pnGvN9IVLocLHxGYIzFhg6fUQ+5th6P4dv4eW9jX3DSIj7A==",
      "dev": true,
      "license": "MIT",
      "engines": {
        "node": ">=12"
      },
      "funding": {
        "url": "https://github.com/sponsors/jonschlinkert"
      }
    },
    "node_modules/to-regex-range": {
      "version": "5.0.1",
      "resolved": "https://registry.npmjs.org/to-regex-range/-/to-regex-range-5.0.1.tgz",
      "integrity": "sha512-65P7iz6X5yEr1cwcgvQxbbIw7Uk3gOy5dIdtZ4rDveLqhrdJP+Li/Hx6tyK0NEb+2GCyneCMJiGqrADCSNk8sQ==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "is-number": "^7.0.0"
      },
      "engines": {
        "node": ">=8.0"
      }
    },
    "node_modules/ts-interface-checker": {
      "version": "0.1.13",
      "resolved": "https://registry.npmjs.org/ts-interface-checker/-/ts-interface-checker-0.1.13.tgz",
      "integrity": "sha512-Y/arvbn+rrz3JCKl9C4kVNfTfSm2/mEp5FSz5EsZSANGPSlQrpRI5M4PKF+mJnE52jOO90PnPSc3Ur3bTQw0gA==",
      "dev": true,
      "license": "Apache-2.0"
    },
    "node_modules/update-browserslist-db": {
      "version": "1.2.3",
      "resolved": "https://registry.npmjs.org/update-browserslist-db/-/update-browserslist-db-1.2.3.tgz",
      "integrity": "sha512-Js0m9cx+qOgDxo0eMiFGEueWztz+d4+M3rGlmKPT+T4IS/jP4ylw3Nwpu6cpTTP8R1MAC1kF4VbdLt3ARf209w==",
      "dev": true,
      "funding": [
        {
          "type": "opencollective",
          "url": "https://opencollective.com/browserslist"
        },
        {
          "type": "tidelift",
          "url": "https://tidelift.com/funding/github/npm/browserslist"
        },
        {
          "type": "github",
          "url": "https://github.com/sponsors/ai"
        }
      ],
      "license": "MIT",
      "dependencies": {
        "escalade": "^3.2.0",
        "picocolors": "^1.1.1"
      },
      "bin": {
        "update-browserslist-db": "cli.js"
      },
      "peerDependencies": {
        "browserslist": ">= 4.21.0"
      }
    },
    "node_modules/use-sync-external-store": {
      "version": "1.6.0",
      "resolved": "https://registry.npmjs.org/use-sync-external-store/-/use-sync-external-store-1.6.0.tgz",
      "integrity": "sha512-Pp6GSwGP/NrPIrxVFAIkOQeyw8lFenOHijQWkUTrDvrF4ALqylP2C/KCkeS9dpUM3KvYRQhna5vt7IL95+ZQ9w==",
      "license": "MIT",
      "peerDependencies": {
        "react": "^16.8.0 || ^17.0.0 || ^18.0.0 || ^19.0.0"
      }
    },
    "node_modules/util-deprecate": {
      "version": "1.0.2",
      "resolved": "https://registry.npmjs.org/util-deprecate/-/util-deprecate-1.0.2.tgz",
      "integrity": "sha512-EPD5q1uXyFxJpCrLnCc1nHnq3gOa6DZBocAIiI2TaSCA7VCJ1UJDMagCzIkXNsUYfD1daK//LTEQ8xiIbrHtcw==",
      "dev": true,
      "license": "MIT"
    },
    "node_modules/vite": {
      "version": "5.4.21",
      "resolved": "https://registry.npmjs.org/vite/-/vite-5.4.21.tgz",
      "integrity": "sha512-o5a9xKjbtuhY6Bi5S3+HvbRERmouabWbyUcpXXUA1u+GNUKoROi9byOJ8M0nHbHYHkYICiMlqxkg1KkYmm25Sw==",
      "dev": true,
      "license": "MIT",
      "dependencies": {
        "esbuild": "^0.21.3",
        "postcss": "^8.4.43",
        "rollup": "^4.20.0"
      },
      "bin": {
        "vite": "bin/vite.js"
      },
      "engines": {
        "node": "^18.0.0 || >=20.0.0"
      },
      "funding": {
        "url": "https://github.com/vitejs/vite?sponsor=1"
      },
      "optionalDependencies": {
        "fsevents": "~2.3.3"
      },
      "peerDependencies": {
        "@types/node": "^18.0.0 || >=20.0.0",
        "less": "*",
        "lightningcss": "^1.21.0",
        "sass": "*",
        "sass-embedded": "*",
        "stylus": "*",
        "sugarss": "*",
        "terser": "^5.4.0"
      },
      "peerDependenciesMeta": {
        "@types/node": {
          "optional": true
        },
        "less": {
          "optional": true
        },
        "lightningcss": {
          "optional": true
        },
        "sass": {
          "optional": true
        },
        "sass-embedded": {
          "optional": true
        },
        "stylus": {
          "optional": true
        },
        "sugarss": {
          "optional": true
        },
        "terser": {
          "optional": true
        }
      }
    },
    "node_modules/yallist": {
      "version": "3.1.1",
      "resolved": "https://registry.npmjs.org/yallist/-/yallist-3.1.1.tgz",
      "integrity": "sha512-a4UGQaWPH59mOXUYnAG2ewncQS4i4F43Tv3JoAM+s2VDAmS9NsK8GpDMLrCHPksFT7h3K6TOoUNn2pb7RoXx4g==",
      "dev": true,
      "license": "ISC"
    },
    "node_modules/zustand": {
      "version": "4.5.7",
      "resolved": "https://registry.npmjs.org/zustand/-/zustand-4.5.7.tgz",
      "integrity": "sha512-CHOUy7mu3lbD6o6LJLfllpjkzhHXSBlX8B9+qPddUsIfeF5S/UZ5q0kmCsnRqT1UHFQZchNFDDzMbQsuesHWlw==",
      "license": "MIT",
      "dependencies": {
        "use-sync-external-store": "^1.2.2"
      },
      "engines": {
        "node": ">=12.7.0"
      },
      "peerDependencies": {
        "@types/react": ">=16.8",
        "immer": ">=9.0.6",
        "react": ">=16.8"
      },
      "peerDependenciesMeta": {
        "@types/react": {
          "optional": true
        },
        "immer": {
          "optional": true
        },
        "react": {
          "optional": true
        }
      }
    }
  }
}

```

**File: `main.py`**
```python
import asyncio
import json
import os
import signal
import traceback
from dotenv import load_dotenv
from confluent_kafka import Consumer, Producer

from vector_db.memory import QdrantMemory
from vector_db.tool_registry import ToolRegistry
from tools.web_search import WebSearchTool
from tools.file_system import FileSystemTool
from tools.python_executor import PythonExecutorTool
from tools.http_request import HttpTool

from engine.react_loop import AgentEngine
from engine.copilot import CopilotEngine
from engine.tool_generator import ToolGenerator
from engine.dag_orchestrator import DagOrchestrator

load_dotenv()

async def main():
    kafka_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    conf_consumer = {
        'bootstrap.servers': kafka_servers,
        'group.id': 'nexus-autonomous-worker',
        'auto.offset.reset': 'latest'
    }
    
    producer = Producer({'bootstrap.servers': kafka_servers})
    consumer = Consumer(conf_consumer)
    # Listen to execution tasks only, chat is handled by backend
    consumer.subscribe(['agent-tasks'])

    qdrant_host = os.getenv("QDRANT_HOST", "localhost")
    qdrant_port = int(os.getenv("QDRANT_PORT", 6333))
    
    memory = QdrantMemory(host=qdrant_host, port=qdrant_port)
    tool_registry = ToolRegistry(host=qdrant_host, port=qdrant_port)
    
    tools_dict = {
        "web_search": WebSearchTool(),
        "file_system": FileSystemTool(),
        "python_executor": PythonExecutorTool(),
        "http_request": HttpTool()
    }
    for t in tools_dict.values(): tool_registry.register_tool(t)

    api_key = os.getenv("GROQ_API_KEY")
    
    engine = AgentEngine(api_key=api_key, kafka_producer=producer, memory=memory, available_tools=tools_dict)
    tool_generator = ToolGenerator(api_key=api_key, tool_registry=tool_registry)
    orchestrator = DagOrchestrator(agent_engine=engine, tool_generator=tool_generator, tool_registry=tool_registry)

    print("🚀 NEXUS Autonomous Worker (Task Listener) запущено!")

    run = True
    def stop(s, f): nonlocal run; run = False
    signal.signal(signal.SIGINT, stop)

    while run:
        try:
            msg = await asyncio.to_thread(consumer.poll, 1.0)
            if msg is None or msg.error(): continue

            topic = msg.topic()
            payload = json.loads(msg.value().decode('utf-8'))
            task_id = payload.get("task_id", "unknown")

            if topic == 'agent-tasks':
                print(f"📥 Отримано нову задачу на виконання: {task_id}")
                task_desc = payload.get("task_description", "")
                
                # Start Alpha execution phase (which triggers the ReAct loop)
                asyncio.create_task(orchestrator.run_alpha_phase({"task_summary": task_desc}, task_id))

        except Exception as e:
            print(f"❌ Критична помилка циклу воркера: {e}")
            await asyncio.sleep(1)

    consumer.close()
    print("👋 Воркер завершив роботу.")

if __name__ == "__main__":
    asyncio.run(main())

```

**File: `NEXUS_ARCHITECTURE_v3.md`**
```markdown
# 🧠 NEXUS AGENT — Архітектурна Концепція v3.0
> Фінальна версія. Інтегровано всі зауваження команди та зовнішній аналіз.

---

## 1. Візія та Головна Концепція

Ринок переповнений примітивними чат-ботами зі статичними промптами та ручним drag-and-drop. Наша концепція — **AI, що проектує, програмує та оркеструє AI**.

**NEXUS AGENT** — це **Agentic Studio (Agent Factory)**. Користувач описує бізнес-задачу в чаті. **Головний Мета-Оркестратор** самостійно збирає вимоги, проектує пайплайн, генерує кастомні Python-інструменти та розгортає повноцінного AI-агента. 

Граф на фронтенді — це **НЕ інструмент побудови**. Це **"Дзеркало Свідомості"**: він будується після і під час виконання, відображаючи реальні дії агента, згруповані в логічні блоки.

---

## 2. Ключові Архітектурні Принципи (Execution Engine)

### 📐 Принцип 1: Triangulation (Консиліум Експертів)

Для критичних рішень (планування архітектури, генерація коду агента, складний аналіз) — **ніколи не одна модель**. Запит паралельно через `asyncio.gather()` йде в "Зоопарк":

| Модель | Роль | Tool Calling |
|---|---|---|
| `meta-llama/llama-4-scout-17b-16e-instruct` | Головний аналітик + Vision | ✅ |
| `llama-3.3-70b-versatile` | Глибокий аналітик | ✅ |
| `qwen/qwen3-32b` | Альтернативна точка зору | ✅ |
| `openai/gpt-oss-120b` | Важкий арбітр | ✅ |
| `openai/gpt-oss-20b` | Швидкий валідатор | ✅ |
| `llama-3.1-8b-instant` | Суддя / Summary Maker (швидкий) | ✅ |

**Суддя** (`llama-3.1-8b-instant` або `openai/gpt-oss-20b`) читає всі відповіді й формує єдиний консенсусний план.

> ⚠️ Triangulation — тільки для вузлів критичних рішень. Рутинні операції — одна модель.

### 🛡 Принцип 1.5: Guardrails (окремий шар безпеки)

`meta-llama/llama-prompt-guard-2-86m` — це **класифікатор, не генеративна модель**. Він не підтримує tool calling. Він використовується як окремий `async` middleware-виклик **до** передачі запиту в основний LLM:

```python
# Виклик через стандартний Groq chat completions API
# Повертає: label BENIGN / INJECTION / JAILBREAK + score
response = groq.chat.completions.create(
    model="meta-llama/llama-prompt-guard-2-86m",
    messages=[{"role": "user", "content": user_input}]
)
label = response.choices[0].message.content  # "BENIGN" або "INJECTION"
```

Застосовується до:
1. Вхідних запитів від користувача до Оркестратора
2. Вхідних запитів до кожного задеплоєного агента (через `/chat` endpoint)

### 🗜 Принцип 2: Context Compression ("Не засирай контекст")

Кожна група міні-агентів працює за чітким циклом з обов'язковими summary-кроками:

```
[Завдання + Summary попереднього кроку]
        ↓
[Консиліум / Основна Дія — Tool Call або генерація]
        ↓
[Верифікатор — окремий LLM-виклик: "Результат коректний? Які помилки?"]
        ↓
[Summary Maker — llama-3.1-8b-instant стискає результат у ≤5 речень]
        ↓
[Передає: Summary + нове Завдання → наступній групі]
```

100 curl-запитів → в наступну ітерацію йде тільки `"Зібрано 847 товарів, 12 помилок 404, avg $42"`.

### 🔄 Принцип 3: Self-Organizing Mini-Agent Groups

Оркестратор **не захардкоджує** склад груп. Він вирішує динамічно на основі задачі. Частково цей функціонал є і **всередині** фінального агента — агент теж може розбивати підзадачі. Приклад:
- Парсинг: `[Scraper] → [Cleaner] → [Verifier]`
- Аналітика: `[Fetcher] → [Triangulation Council] → [Analyst] → [Report Writer]`

### 🛡 Принцип 4: Dynamic Sandboxing

- **Alpha/Beta:** Агент виконується **в одному Python-процесі** (логічна ізоляція через окремий event loop). Docker за 60 секунд — нереально.
- **Release:** Агент пакується у Docker-образ + K8s Deployment YAML. Повна фізична ізоляція.

---

## 3. Повний Флоу: від Ідеї до Деплою

### Фаза 0: Збір Вимог

```
Користувач → чат → "Хочу агента для аналізу продажів"
                         ↓
         Guardrail перевірка (llama-prompt-guard-2-86m)
                         ↓
         Оркестратор: 1-2 уточнюючих питання
         + генерує "Артефакти вимог" (список тулів, архітектура)
                         ↓
         Підтвердження → старт
```

### Фаза 1: ALPHA (60 секунд)

- Оркестратор через **Triangulation** вибирає архітектуру
- Збирає агента з **базових наявних скілів** (без генерації нових інструментів)
- Запускає в **in-process режимі** (без Docker)
- Повертає тестовий API endpoint або iframe-preview
- Запускає **Assisted Testing**: або користувач надсилає тестовий запит, або Оркестратор сам генерує і перевіряє
- Якщо тест провалився — автоматичний запуск Beta

### Фаза 2: BETA (Custom Engineering)

- Оркестратор визначає: стандартних скілів не вистачає
- Запускає `tool_generator.py` → генерує новий Python-код → зберігає у `workspace/custom_tools/` + Qdrant
- Re-inject інструменту в агента без повного перезапуску
- Новий раунд Assisted Testing
- Все ще **in-process** виконання

### Фаза 3: RELEASE (Deploy Anywhere)

- Консиліум + користувач задоволені результатом
- Пакування: фінальний YAML/JSON маніфест агента
- Генерація **Dockerfile** + **K8s Deployment YAML** для ізоляції
- Деплой у K3s контейнер
- Генерація: **REST API ключ** + **JS iframe-віджет** для зовнішнього сайту

---

## 4. UI/UX: Граф як "Дзеркало Свідомості"

### Ключовий конфлікт (виявлений зовнішнім аналізом)

**Зараз у коді:** `useStore.js` і `dag_orchestrator.py` залежать від статичного YAML → Graph синхронізації. Граф будується ДО виконання.

**Має бути:** Граф будується ПІСЛЯ/ПІД ЧАС виконання. `FlowCanvas.jsx` має підписатись на SSE/WebSocket і динамічно додавати ноди в реальному часі.

### Структура Графа (post-execution)

```
[Нода] = логічна група мікро-дій з однією метою
  → клік: показує повний лог всіх дій всередині (для валідації)

[Шина даних] = ребро графа з метаданими про payload
  → клік: показує файли/JSON що передались між нодами
```

Класифікація виконується `engine/graph_compiler.py`:
- Вхід: raw execution log з Kafka (список `ActionLog`)
- `llama-3.1-8b-instant` класифікує батчі дій у логічні групи
- Вихід: ноди + шини → відправляються через Kafka → SSE → фронтенд

### Міні-Оркестратор (Copilot-чат — права панель)

Якщо щось не подобається — пишеш у чат **або** виділяєш конкретні дії/ноди/шини.

Copilot класифікує фідбек на 4 інтенти:

| Intent | Приклад | Дія |
|---|---|---|
| `MICRO` | "Зміни тон відповіді" | Править system_prompt напряму |
| `MEDIUM` | "Додай ще одне джерело" | Запускає `tool_generator` → новий тул |
| `MAJOR` | "Повністю змінити логіку пайплайну" | Передає Meta-Оркестратору → ітерація |
| `REVISION` | "Тут помилка в парсингу" | Аналізує лог → MEDIUM або MAJOR |

### Low-code Конфігуратор (вимога хакатону)

Окрема вкладка "Configuration" поруч з графом:
- **System Prompt** — textarea для ручного редагування
- **Tools** — checkboxes (динамічно з `tool_registry`)
- **Guardrails** — checkboxes: "Block Injections", "Require Human Approval"

Параметри з UI передаються у `AgentEngine.run()` і застосовуються під час виконання ReAct циклу.

---

## 5. Технічна Реалізація

### Повний Стек Моделей

| Модель | Призначення | Tool Call |
|---|---|---|
| `meta-llama/llama-4-scout-17b-16e-instruct` | Основний аналітик Оркестратора, Vision | ✅ |
| `llama-3.3-70b-versatile` | Triangulation — глибокий аналіз | ✅ |
| `qwen/qwen3-32b` | Triangulation — альтернативна думка | ✅ |
| `openai/gpt-oss-120b` | Triangulation — важкий арбітр | ✅ |
| `openai/gpt-oss-20b` | Швидкий валідатор | ✅ |
| `llama-3.1-8b-instant` | Суддя, Summary Maker, Верифікатор | ✅ |
| `openai/gpt-oss-safeguard-20b` | Контент-модерація (policy-based) | — |
| `meta-llama/llama-prompt-guard-2-86m` | **Classifier** — Prompt Injection Guard | ❌ (не потрібен) |

### Інфраструктура

| Компонент | Технологія |
|---|---|
| LLM API | Groq (всі моделі вище) |
| Шина Даних | Kafka (KRaft) |
| Streaming до UI | Server-Sent Events (SSE) через FastAPI |
| Векторна БД | Qdrant (real instance в docker-compose) |
| Виконання Alpha/Beta | Python Async (in-process, логічна ізоляція) |
| Виконання Release | Docker + K3s |
| UI | React Flow + Monaco Editor + Zustand |
| Backend | FastAPI (Python Async) |

### Поточна Структура (що є і що треба доробити)

```
engine/
  dag_orchestrator.py  — ⚠️ Рефакторинг: забрати статичний YAML, залишити як менеджер фаз
  react_loop.py        — ⚠️ Додати: Верифікатор + Summary після кожної ітерації
  consensus.py         — ⚠️ Перевірити: asyncio.gather() + всі моделі зі стеку
  graph_compiler.py    — 🔴 Реалізувати: post-execution класифікація дій у ноди
  copilot.py           — ⚠️ Додати: REVISION intent + routing логіку
  tool_generator.py    — ✅ Є і працює

tools/                 — ✅ Всі базові тули є
vector_db/             — ⚠️ Перевірити підключення до реального Qdrant
backend/
  main.py              — ⚠️ Додати: SSE endpoint + Guardrail middleware
  kafka_producer.py    — ✅ Є
src/
  store/useStore.js    — ⚠️ Замінити polling на SSE stream для графа
  components/flow/     — ⚠️ Ноди мають рендеритись з SSE, не з YAML
  components/layout/   — 🔴 Додати: Configuration Tab (low-code UI)
k8s/                   — ⚠️ Додати: шаблон для генерації K8s маніфесту агента
```

---

## 6. Статус Реалізації

### ✅ Підтверджено що працює
- ReAct Loop з Kafka стрімінгом (`agent-steps`)
- Triangulation структура в `consensus.py` (потребує перевірки паралельності)
- Tool Generator пише реальний Python-код
- `_compress_context` базова реалізація
- Widget API endpoint `/api/v1/widget/{job_id}`
- React Flow граф з кастомними нодами (Main, Critic, Summary, Universal)
- Zustand стор з polling для статусу

### 🔴 Критично для Demo (не реалізовано)
1. **Граф post-execution** — найбільший gap: граф із YAML замість динамічного
2. **SSE/WebSocket** замість polling — Kafka → FastAPI SSE → React
3. **Requirement Gathering** діалог в Copilot
4. **Configuration Tab** (low-code UI) — вимога хакатону
5. **REVISION intent** в Copilot + smart routing
6. **Guardrails middleware** в FastAPI (llama-prompt-guard-2-86m)
7. **Alpha/Beta/Release** стейдж-менеджмент з явним переходом між фазами
8. **Widget Export** — API ключ + iframe код для зовнішнього сайту

### 🟡 Потребує перевірки/доробки
- `consensus.py` — паралельність через `asyncio.gather()`
- `vector_db/` — реальний Qdrant чи in-memory mock
- `react_loop.py` — Верифікатор + Summary як окремі sub-calls

---

## 7. Demo Script (7 хвилин — що МАЄ працювати)

```
[0:00] Відкрити платформу — порожній граф + чат
[0:10] Ввести: "Хочу агента для аналізу продажів Shopify"
[0:20] Оркестратор уточнює: "CSV чи API? Формат звіту?"
[0:35] Відповідь → "Будую агента..."
[0:40] Граф ПОЧИНАЄ РОСТИ в реальному часі (ноди з'являються під час роботи)
[1:30] "Альфа готова. Тестуємо?"
[1:45] Тестовий запит у iframe-preview всередині IDE
[2:00] Результат. Користувач: "Зроби аналіз детальнішим"
[2:15] Copilot: MEDIUM → генерує custom Shopify parser tool
[3:00] Граф оновився. Нова нода "Custom Shopify Parser"
[3:30] Клік на ноду → детальний лог всередині (валідація)
[4:00] "Release ready" → клік "Deploy"
[4:10] API ключ + iframe код з'явились у UI
[4:20] Вставити iframe в зовнішній HTML
[4:30] Агент працює на зовнішньому сайті незалежно
```

```

**File: `tools/base_tool.py`**
```python
from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseTool(ABC):
    """
    Абстрактний базовий клас для всіх інструментів агента.
    """
    def __init__(self, name: str, description: str, parameters_schema: Dict[str, Any]):
        self.name = name
        self.description = description
        self.parameters_schema = parameters_schema

    @abstractmethod
    async def execute(self, **kwargs) -> Any:
        """
        Метод для виконання основної логіки інструменту.
        """
        pass

    def to_openai_tool(self) -> Dict[str, Any]:
        """
        Повертає опис інструменту у форматі OpenAI (для Groq).
        """
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters_schema
            }
        }

```

**File: `tools/file_system.py`**
```python
import os
from tools.base_tool import BaseTool
from typing import Any, Dict

class FileSystemTool(BaseTool):
    """
    Інструмент для безпечної роботи з файловою системою в межах директорії ./workspace.
    """
    def __init__(self):
        self.base_path = os.path.abspath("./workspace")
        if not os.path.exists(self.base_path):
            os.makedirs(self.base_path)
            
        schema = {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string", 
                    "enum": ["read", "write", "list"],
                    "description": "Дія: прочитати, записати або переглянути список файлів"
                },
                "filename": {"type": "string", "description": "Ім'я файлу (для read/write)"},
                "content": {"type": "string", "description": "Вміст файлу (лише для write)"}
            },
            "required": ["action"]
        }
        super().__init__(
            name="file_system",
            description="Дозволяє читати, записувати та переглядати файли в папці ./workspace",
            parameters_schema=schema
        )

    def _get_safe_path(self, filename: str) -> str:
        safe_path = os.path.abspath(os.path.join(self.base_path, filename))
        if not safe_path.startswith(self.base_path):
            raise PermissionError("Спроба доступу за межі робочої директорії!")
        return safe_path

    async def execute(self, action: str, filename: str = None, content: str = None) -> str:
        try:
            if action == "list":
                files = os.listdir(self.base_path)
                return f"Файли в директорії: {', '.join(files) if files else 'пусто'}"
            
            if not filename:
                return "Помилка: Потрібно вказати ім'я файлу."
                
            path = self._get_safe_path(filename)
            
            if action == "read":
                if not os.path.exists(path):
                    return f"Помилка: Файл {filename} не існує."
                with open(path, 'r', encoding='utf-8') as f:
                    return f.read()
                    
            if action == "write":
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(content or "")
                return f"Файл {filename} успішно записано."
                
            return "Невідома дія."
        except Exception as e:
            return f"Помилка файлової системи: {str(e)}"

```

**File: `tools/http_request.py`**
```python
import urllib.request
import urllib.parse
import json
from tools.base_tool import BaseTool
from typing import Any

class HttpTool(BaseTool):
    """
    Інструмент для виконання HTTP-запитів до зовнішніх API.
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "Повний URL для запиту"
                },
                "method": {
                    "type": "string",
                    "enum": ["GET", "POST"],
                    "description": "HTTP метод"
                },
                "headers": {
                    "type": "object",
                    "description": "Словник заголовків (опціонально)",
                    "additionalProperties": {"type": "string"}
                },
                "body": {
                    "type": "object",
                    "description": "JSON тіло запиту (опціонально, зазвичай для POST)",
                    "additionalProperties": True
                }
            },
            "required": ["url", "method"]
        }
        super().__init__(
            name="http_request",
            description="Виконує HTTP GET або POST запити. Дозволяє взаємодіяти зі сторонніми сервісами та API.",
            parameters_schema=schema
        )

    async def execute(self, url: str, method: str, headers: dict = None, body: dict = None) -> str:
        try:
            req_headers = headers or {}
            
            # Якщо є тіло, конвертуємо в байти і додаємо заголовок Content-Type
            data = None
            if body and method.upper() == "POST":
                data = json.dumps(body).encode('utf-8')
                if "Content-Type" not in req_headers:
                    req_headers["Content-Type"] = "application/json"

            req = urllib.request.Request(
                url=url, 
                data=data, 
                headers=req_headers, 
                method=method.upper()
            )

            with urllib.request.urlopen(req, timeout=10) as response:
                status = response.getcode()
                content = response.read().decode('utf-8')
                return f"Status: {status}\nResponse:\n{content}"

        except urllib.error.HTTPError as e:
            # Перехоплюємо помилки HTTP (404, 500 тощо), щоб агент міг їх прочитати
            error_content = e.read().decode('utf-8', errors='ignore')
            return f"HTTP Error {e.code}: {e.reason}\nDetails:\n{error_content}"
        except urllib.error.URLError as e:
            return f"Помилка з'єднання: {e.reason}"
        except Exception as e:
            return f"Непередбачена помилка під час HTTP-запиту: {str(e)}"

```

**File: `tools/python_executor.py`**
```python
import subprocess
import sys
from tools.base_tool import BaseTool
from typing import Any

class PythonExecutorTool(BaseTool):
    """
    Інструмент для виконання коду Python у фоновому процесі.
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "code": {
                    "type": "string",
                    "description": "Повний код Python для виконання"
                }
            },
            "required": ["code"]
        }
        super().__init__(
            name="python_executor",
            description="Виконує код Python та повертає STDOUT/STDERR. Має таймаут 10 секунд.",
            parameters_schema=schema
        )

    async def execute(self, code: str) -> str:
        try:
            # Виконання коду через subprocess для ізоляції
            process = subprocess.Popen(
                [sys.executable, "-c", code],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            try:
                stdout, stderr = process.communicate(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                return "Помилка: Перевищено таймаут виконання (10 секунд)."
                
            result = ""
            if stdout:
                result += f"STDOUT:\n{stdout}\n"
            if stderr:
                result += f"STDERR:\n{stderr}"
                
            return result or "Код виконано успішно (вихід порожній)."
            
        except Exception as e:
            return f"Критична помилка виконання: {str(e)}"

```

**File: `tools/web_search.py`**
```python
from tools.base_tool import BaseTool
from duckduckgo_search import DDGS
from typing import Any
import json

class WebSearchTool(BaseTool):
    """
    Інструмент для реального пошуку інформації в інтернеті через DuckDuckGo.
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Пошуковий запит для пошукової системи"
                }
            },
            "required": ["query"]
        }
        super().__init__(
            name="web_search",
            description="Шукає актуальну інформацію в інтернеті. Повертає список сніпетів.",
            parameters_schema=schema
        )

    async def execute(self, query: str) -> str:
        try:
            results = []
            # Використовуємо DuckDuckGo для пошуку (безкоштовно, без API ключів)
            with DDGS() as ddgs:
                for r in ddgs.text(query, max_results=3):
                    results.append({
                        "title": r.get("title"),
                        "body": r.get("body"),
                        "link": r.get("href")
                    })
            
            if not results:
                return f"На жаль, за запитом '{query}' нічого не знайдено."
                
            return json.dumps(results, ensure_ascii=False)
        except Exception as e:
            return f"Помилка під час пошуку: {str(e)}"

```

**File: `vector_db/memory.py`**
```python
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.models import VectorParams, Distance
from fastembed import TextEmbedding
import uuid
import os
from typing import List, Dict, Any

class QdrantMemory:
    """
    Клас для роботи з векторною базу даних Qdrant. 
    Тепер підтримує збереження та отримання контексту задачі.
    """
    def __init__(self, host: str = None, port: int = None):
        q_host = host or os.getenv("QDRANT_HOST", "localhost")
        q_port = port or int(os.getenv("QDRANT_PORT", 6333))
        
        self.client = QdrantClient(host=q_host, port=q_port)
        self.collection_name = "agent_memory"
        self._embedding_model = None
        self._ensure_collection()

    @property
    def embedding_model(self):
        if self._embedding_model is None:
            self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return self._embedding_model

    def _ensure_collection(self):
        try:
            collections = [c.name for c in self.client.get_collections().collections]
            if self.collection_name not in collections:
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
                )
                print(f"✅ Collection {self.collection_name} initialized.")
        except Exception as e:
            print(f"❌ Qdrant Connection Error (Memory): {e}")

    def save_node_result(self, task_id: str, node_id: str, content: str):
        """Зберігає результат виконання конкретної ноди."""
        try:
            embeddings = list(self.embedding_model.embed([content]))
            vector = [float(x) for x in embeddings[0]]
            
            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=str(uuid.uuid4()),
                        vector=vector,
                        payload={
                            "task_id": task_id,
                            "node_id": node_id,
                            "content": content,
                            "type": "node_result"
                        }
                    )
                ]
            )
        except Exception as e:
            print(f"❌ Error saving node result: {e}")

    def get_task_context(self, task_id: str) -> str:
        """Збирає всі попередні результати по задачі у єдиний контекст."""
        try:
            results, _ = self.client.scroll(
                collection_name=self.collection_name,
                scroll_filter=models.Filter(
                    must=[
                        models.FieldCondition(key="task_id", match=models.MatchValue(value=task_id)),
                        models.FieldCondition(key="type", match=models.MatchValue(value="node_result"))
                    ]
                ),
                limit=100
            )
            
            if not results:
                return "Попередні кроки відсутні."
                
            context = "Контекст попередніх кроків виконання:\n"
            for res in results:
                node = res.payload.get("node_id")
                content = res.payload.get("content")
                context += f"--- Результат ноди {node} ---\n{content}\n"
            
            return context
        except Exception as e:
            print(f"❌ Error getting task context: {e}")
            return "Не вдалося отримати контекст."

    def save_text(self, text: str, metadata: dict = None):
        """Збереження довільного тексту."""
        try:
            embeddings = list(self.embedding_model.embed([text]))
            vector = [float(x) for x in embeddings[0]]
            self.client.upsert(
                collection_name=self.collection_name,
                points=[models.PointStruct(id=str(uuid.uuid4()), vector=vector, payload={"text": text, **(metadata or {})})]
            )
        except Exception as e:
            print(f"❌ Qdrant Memory Error: {e}")

```

**File: `vector_db/tool_registry.py`**
```python
import json
import uuid
import os
from typing import List, Dict, Any, Optional
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.models import VectorParams, Distance
from fastembed import TextEmbedding
from tools.base_tool import BaseTool


class ToolRegistry:
    """
    Реєстр інструментів, що використовує Qdrant для семантичного пошуку підходящих інструментів для задачі.
    """

    def __init__(self, host: str = None, port: int = None):
        # Use env vars if not provided, fallback to defaults
        q_host = host or os.getenv("QDRANT_HOST", "localhost")
        q_port = port or int(os.getenv("QDRANT_PORT", 6333))
        
        self.client = QdrantClient(host=q_host, port=q_port)
        self.collection_name = "nexus_tools"
        self._embedding_model = None
        self._ensure_collection()

    @property
    def embedding_model(self):
        if self._embedding_model is None:
            # Using fastembed for performance in the hackathon
            self._embedding_model = TextEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
        return self._embedding_model

    def _ensure_collection(self):
        try:
            collections = [c.name for c in self.client.get_collections().collections]
            if self.collection_name not in collections:
                self.client.create_collection(
                    collection_name=self.collection_name,
                    # all-MiniLM-L6-v2 has size 384
                    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
                )
                print(f"✅ Collection {self.collection_name} initialized.")
        except Exception as e:
            print(f"❌ Qdrant Connection Error: {e}")

    def register_tool(self, tool: BaseTool):
        """
        Реєструє інструмент у векторній базі даних.
        """
        try:
            description_text = f"Tool Name: {tool.name}. Description: {tool.description}"
            embeddings = list(self.embedding_model.embed([description_text]))
            vector = [float(x) for x in embeddings[0]]

            schema_json = json.dumps(tool.to_openai_tool(), ensure_ascii=False)
            tool_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, tool.name))

            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=tool_id,
                        vector=vector,
                        payload={
                            "name": tool.name,
                            "description": tool.description,
                            "parameters": tool.parameters_schema,
                            "openai_format": tool.to_openai_tool(),
                            "schema": schema_json
                        }
                    )
                ]
            )
        except Exception as e:
            print(f"❌ Error registering tool {tool.name}: {e}")

    def find_tools_for_task(self, task_description: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Знаходить найбільш підходящі інструменти для конкретної задачі.
        """
        try:
            embeddings = list(self.embedding_model.embed([task_description]))
            vector = [float(x) for x in embeddings[0]]

            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=vector,
                limit=top_k
            )
            return [res.payload for res in results]
        except Exception as e:
            print(f"❌ Error searching tools: {e}")
            return []

    def get_tool_schema(self, tool_name: str) -> Optional[Dict[str, Any]]:
        """
        Шукає схему інструменту за його точною назвою.
        """
        try:
            results, _ = self.client.scroll(
                collection_name=self.collection_name,
                scroll_filter=models.Filter(
                    must=[
                        models.FieldCondition(
                            key="name",
                            match=models.MatchValue(value=tool_name)
                        )
                    ]
                ),
                limit=1
            )

            if results:
                return results[0].payload.get("openai_format")
            return None
        except Exception as e:
            print(f"❌ Error getting tool schema {tool_name}: {e}")
            return None

    def search_tools(self, query: str, limit: int = 5):
        """Шукає інструменти за описом"""
        try:
            embeddings = list(self.embedding_model.embed([query]))
            vector = [float(x) for x in embeddings[0]]

            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=vector,
                limit=limit
            )

            found_tools = []
            for res in results:
                schema_str = res.payload.get("schema")
                if schema_str:
                    found_tools.append(json.loads(schema_str))

            return found_tools
        except Exception as e:
            print(f"❌ Error searching tools for query '{query}': {e}")
            return []

```

**File: `engine/tool_generator.py`**
```python
import os
import importlib.util
import sys
import json
import traceback
from groq import AsyncGroq
from vector_db.tool_registry import ToolRegistry
from tools.base_tool import BaseTool
from typing import Any, List, Dict

class ToolGenerator:
    """
    Агентний генератор інструментів.
    Підтримує ітеративне виправлення помилок (Self-Correction), якщо згенерований код не працює.
    """
    def __init__(self, api_key: str, tool_registry: ToolRegistry):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_registry = tool_registry
        self.custom_tools_dir = os.path.abspath("./workspace/custom_tools")
        self.model = "llama-3.3-70b-versatile"
        
        if not os.path.exists(self.custom_tools_dir):
            os.makedirs(self.custom_tools_dir)
        if self.custom_tools_dir not in sys.path:
            sys.path.append(self.custom_tools_dir)

    async def generate_and_register_tool(self, tool_name: str, task_description: str, max_retries: int = 3) -> str:
        """
        Генерує інструмент, намагаючись автоматично виправити помилки в коді до 3 разів.
        """
        # Жорстка перевірка на назву (захист від NoneType)
        tool_name = (tool_name or "custom_tool").lower()
        
        print(f"🤖 [Генератор] Починаю створення інструмента: {tool_name}")
        
        system_prompt = f"""
Ти Senior Python Developer. Напиши код для інструменту, що наслідує BaseTool.
Інструмент: {tool_name}
Задача: {task_description}

ПРИКЛАД ПРАВИЛЬНОЇ ІНІЦІАЛІЗАЦІЇ:
```python
from tools.base_tool import BaseTool

class MyTool(BaseTool):
    def __init__(self):
        schema = {{
            "type": "object",
            "properties": {{
                "param": {{"type": "string", "description": "опис"}}
            }},
            "required": ["param"]
        }}
        super().__init__(
            name="{tool_name}", 
            description="Чіткий опис інструменту", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        return "результат"
```

СУВОРІ ПРАВИЛА:
1. Використовуй ТІЛЬКИ вбудовані бібліотеки Python (urllib.request, json, re, os).
2. КАТЕГОРИЧНО ЗАБОРОНЕНО сторонні ліби (requests, pandas тощо).
3. Поверни ТІЛЬКИ чистий код без пояснень.
"""
        messages = [{"role": "system", "content": system_prompt}]
        last_generated_code = ""

        for attempt in range(max_retries):
            try:
                response = await self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=0.1
                )
                
                code = response.choices[0].message.content.strip()
                code = code.replace("```python", "").replace("```", "").strip()
                last_generated_code = code

                file_name = f"{tool_name}_v{attempt}.py"
                file_path = os.path.join(self.custom_tools_dir, file_name)
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(code)

                module_name = f"dynamic_tool_{tool_name}_{attempt}"
                spec = importlib.util.spec_from_file_location(module_name, file_path)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                tool_class = None
                for attr_name in dir(module):
                    attr = getattr(module, attr_name)
                    if (isinstance(attr, type) and issubclass(attr, BaseTool) and attr is not BaseTool):
                        tool_class = attr
                        break
                
                if not tool_class:
                    raise ImportError("Клас не знайдено.")

                tool_instance = tool_class()
                self.tool_registry.register_tool(tool_instance)
                print(f"✅ [Генератор] Інструмент {tool_name} успішно створено (Спроба {attempt+1})")
                return f"Успішно зареєстровано інструмент {tool_name}."

            except Exception as e:
                error_detail = str(e)
                print(f"⚠️ [Генератор] Спроба {attempt+1} невдала: {error_detail}")
                messages.append({"role": "assistant", "content": last_generated_code})
                messages.append({"role": "user", "content": f"Виправ помилку: {error_detail}. Надішли весь код знову."})
                
                if attempt == max_retries - 1:
                    return f"❌ Помилка: {error_detail}"

        return "❌ Невідома помилка."

```

**File: `engine/consensus.py`**
```python
import asyncio
from groq import AsyncGroq
import os

MODELS_ZOO = [
    "meta-llama/llama-4-scout-17b-16e-instruct",
    "llama-3.3-70b-versatile",
    "qwen/qwen3-32b",
    "openai/gpt-oss-120b",
]
JUDGE_MODEL = "llama-3.1-8b-instant"

async def triangulate(task: str, context: str) -> str:
    """Run task through model zoo in parallel, synthesize with judge."""
    # Assuming API key is set in environment, or we use a global client.
    # To keep it robust, we'll instantiate standard AsyncGroq which picks up GROQ_API_KEY.
    client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))
    
    async def query_model(model: str) -> str:
        try:
            resp = await client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are an expert AI architect. Be concise."},
                    {"role": "user", "content": f"Context: {context}\n\nTask: {task}"}
                ],
                max_tokens=1000
            )
            return f"[{model}]: {resp.choices[0].message.content}"
        except Exception as e:
            return f"[{model}]: Error - {str(e)}"
    
    # TRUE PARALLEL execution
    responses = await asyncio.gather(*[query_model(m) for m in MODELS_ZOO])
    
    # Judge synthesizes
    combined = "\n\n".join(responses)
    try:
        judge_resp = await client.chat.completions.create(
            model=JUDGE_MODEL,
            messages=[{
                "role": "user",
                "content": f"You are a judge. Synthesize these expert opinions into one best answer.\n\n{combined}\n\nTask was: {task}\n\nProvide the single best consensus answer:"
            }],
            max_tokens=800
        )
        return judge_resp.choices[0].message.content
    except Exception as e:
        return f"❌ Error during consensus synthesis: {str(e)}\n\nRaw Responses:\n{combined}"

```

**File: `engine/copilot.py`**
```python
import json
import os
from groq import AsyncGroq
from typing import List, Dict, Any
from engine.tool_generator import ToolGenerator

class CopilotEngine:
    def __init__(self, api_key: str, tool_generator: ToolGenerator):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_generator = tool_generator
        self.model = "llama-3.3-70b-versatile"
        self.scout_model = "meta-llama/llama-4-scout-17b-16e-instruct"
        
        self.system_prompt = (
            "Ти NEXUS META-ORCHESTRATOR - Головний AI-Архітектор.\n"
            "Твоя задача - аналізувати вимоги користувача і пропонувати ПЛАН створення агентів або інструментів.\n"
            "ПРАВИЛО 1: НІКОЛИ не пиши готовий код інструментів у чат. Твоя ціль - лише текстовий план.\n"
            "ПРАВИЛО 2: Коли ти пропонуєш план, ЗАВЖДИ закінчуй повідомлення питанням: 'Чи затверджуєте ви цей план? Напишіть ТАК для запуску.'\n"
            "Завжди відповідай українською мовою."
        )

        self.intake_prompt = """
You are a Requirements Analyst for an AI Agent Factory.
When the user describes a task, respond with:
1. One or two targeted clarifying questions (data source? output format? frequency?)
2. After user answers, generate a "Requirements Artifact" in this JSON format:
{
  "task_summary": "...",
  "required_tools": ["web_search", "http_request", "file_system", "python_executor"],
  "pipeline_sketch": "Fetcher → Analyzer → Report Writer",
  "estimated_complexity": "alpha|beta|release"
}
3. Ask for user confirmation before starting execution.
Always be concise and helpful.
"""

    async def _check_intent(self, message: str, history: List[Dict[str, str]]) -> dict:
        history_text = "\n".join([f"{'User' if m.get('role') in ['user', 'human'] else 'AI'}: {m.get('text', '')}" for m in history[-4:]])
        
        prompt = f"""
Ти класифікатор намірів NEXUS. Проаналізуй ОСТАННЄ повідомлення користувача з урахуванням історії.

Історія:
{history_text}
Останнє повідомлення: {message}

Вибери ОДИН з намірів:
1. "PLANNING" - Користувач дає НОВУ задачу або уточнює вимоги.
2. "APPROVE_TOOL" - Користувач каже "Так/Роби/Згоден" на СТВОРЕННЯ КАСТОМНОГО ІНСТРУМЕНТА.
3. "APPROVE_EXECUTE" - Користувач каже "Так/Роби/Запускай" на ЗАПУСТИТИ АГЕНТА (confirmed plan). Якщо користувач погоджується на запропонований план, повертай intent: APPROVE_EXECUTE.
4. "REVISION" - Користувач знайшов помилку або просить змінити частину вже існуючого плану/результату.

Поверни СТРОГО JSON:
{{
  "intent": "PLANNING" | "APPROVE_TOOL" | "APPROVE_EXECUTE" | "REVISION",
  "target_name": "назва_інструмента_snake_case (якщо APPROVE_TOOL)",
  "task_description": "суть задачі або виправлення",
  "is_confirmed": true/false
}}
"""
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            raw_text = response.choices[0].message.content.strip()
            return json.loads(raw_text)
        except Exception as e:
            print(f"Intent Parse Error: {e}")
            return {"intent": "PLANNING", "target_name": None, "task_description": message, "is_confirmed": False}

    async def chat(self, message: str, active_file: str, file_content: str, history: List[Dict[str, str]]) -> str:
        intent_data = await self._check_intent(message, history)
        intent = intent_data.get("intent", "PLANNING")
        task_desc = intent_data.get("task_description", message)

        # 1. APPROVE_TOOL
        if intent == "APPROVE_TOOL":
            tool_name = intent_data.get("target_name") or "custom_tool"
            tool_msg = await self.tool_generator.generate_and_register_tool(tool_name, task_desc)
            # APPEND THE MAGIC STRING SO THE WIDGET IS GENERATED
            return f"{tool_msg}\n\nACTION_TRIGGER_EXECUTION: Виконай задачу використовуючи новий інструмент {tool_name}: {task_desc}"

        # 2. APPROVE_EXECUTE
        if intent == "APPROVE_EXECUTE":
            return f"ACTION_TRIGGER_EXECUTION: {task_desc}"

        # 3. PLANNING / REVISION
        try:
            # Use Llama-4-Scout for intake/planning as per Task 4
            msgs = [{"role": "system", "content": self.intake_prompt if intent == "PLANNING" else self.system_prompt}]
            for m in history[-6:]:
                role = "assistant" if m.get('role') in ['model', 'assistant'] else "user"
                msgs.append({"role": role, "content": m.get('text', '')})
            msgs.append({"role": "user", "content": message})
            
            resp = await self.client.chat.completions.create(
                model=self.scout_model if intent == "PLANNING" else self.model,
                messages=msgs,
                temperature=0.3
            )
            return resp.choices[0].message.content
        except Exception as e:
            return f"❌ Помилка Copilot: {str(e)}"

```

**File: `engine/dag_orchestrator.py`**
```python
import asyncio
import json
from enum import Enum
from typing import List, Dict, Any
from engine.react_loop import AgentEngine
from engine.tool_generator import ToolGenerator
from vector_db.tool_registry import ToolRegistry

class AgentPhase(str, Enum):
    GATHERING = "gathering"       # Phase 0: Requirement intake
    BUILDING_ALPHA = "building"   # Phase 1: Build from existing skills
    ALPHA_TESTING = "testing"     # Phase 1: Assisted testing
    BUILDING_BETA = "beta"        # Phase 2: Custom tool generation
    BETA_TESTING = "beta_testing" # Phase 2: Testing with new tools
    RELEASING = "releasing"       # Phase 3: Docker + K8s + Widget

class DagOrchestrator:
    """
    Фазовий менеджер життєвого циклу агента.
    Керує переходом між Alpha, Beta та Release стадіями.
    """
    def __init__(self, agent_engine: AgentEngine, tool_generator: ToolGenerator, tool_registry: ToolRegistry):
        self.engine = agent_engine
        self.tool_generator = tool_generator
        self.tool_registry = tool_registry

    async def emit_phase_event(self, job_id: str, phase: AgentPhase, data: dict = None):
        """Повідомляє фронтенд про зміну фази через Kafka."""
        payload = {
            "task_id": job_id,
            "step_type": "job_status",
            "phase": phase.value,
            "content": data or {}
        }
        self.engine._send_to_kafka(job_id, "job_status", payload)

    async def run_alpha_phase(self, requirements: dict, job_id: str):
        """Побудова та тестування Alpha-версії (лише існуючі навички)."""
        await self.emit_phase_event(job_id, AgentPhase.BUILDING_ALPHA)
        
        # Симулюємо підготовку
        await asyncio.sleep(2)
        
        # Запуск в основному рушії
        prompt = requirements.get("task_summary", "Виконай задачу")
        await self.emit_phase_event(job_id, AgentPhase.ALPHA_TESTING, {
            "test_endpoint": f"/api/v1/widget/{job_id}",
            "message": "Alpha agent ready for testing."
        })
        
        # Це запускає фоновий процес виконання
        asyncio.create_task(self.engine.run(task_id=job_id, prompt=prompt))

    async def run_beta_phase(self, feedback: str, job_id: str):
        """Побудова Beta-версії (генерація кастомних інструментів)."""
        await self.emit_phase_event(job_id, AgentPhase.BUILDING_BETA)
        
        # Генерація інструмента на основі фідбеку
        tool_name = f"custom_tool_{job_id[:4]}"
        registration_msg = await self.tool_generator.generate_and_register_tool(tool_name, feedback)
        
        await self.emit_phase_event(job_id, AgentPhase.BETA_TESTING, {
            "new_tool": tool_name,
            "status": registration_msg
        })
        
        # Повторний запуск з новим інструментом
        asyncio.create_task(self.engine.run(task_id=job_id, prompt=f"Виконай задачу, використовуючи {tool_name}: {feedback}"))

    async def run_release_phase(self, job_id: str):
        """Фінальний реліз (Docker + K8s + Widget Code)."""
        await self.emit_phase_event(job_id, AgentPhase.RELEASING)
        
        # Симулюємо генерацію артефактів
        await asyncio.sleep(3)
        
        artifacts = {
            "api_key": f"nxs_live_{job_id[:8]}",
            "api_endpoint": f"http://localhost:8000/api/v1/copilot/chat",
            "iframe_code": f'<iframe src="http://localhost:8000/api/v1/widget/{job_id}" width="400" height="600"></iframe>',
            "widget_script": f'<script src="http://localhost:8000/static/widget.js" data-agent="{job_id}"></script>'
        }
        
        self.engine._send_to_kafka(job_id, "workflow_completed", artifacts, status="completed")
        return artifacts

```

**File: `engine/graph_compiler.py`**
```python
import json
import os
import time
from dataclasses import dataclass, asdict
from typing import List, Dict, Any
from groq import AsyncGroq

@dataclass
class ActionLog:
    timestamp: str
    action_type: str        # "tool_call", "thought", "verification", "summary", "observation"
    tool_name: str | None = None
    input_data: Any = None
    output_data: Any = None
    step_summary: str | None = None

class GraphCompiler:
    """
    Групує мікро-дії агента у логічні високорівневі ноди для візуалізації.
    Використовує LLM для класифікації та іменування нод.
    """
    def __init__(self, api_key: str):
        self.client = AsyncGroq(api_key=api_key)
        self.model = "llama-3.1-8b-instant"

    async def classify_batch_to_node_label(self, actions: List[ActionLog]) -> str:
        """Класифікує групу дій та дає їм зрозумілу назву."""
        summary = "\n".join([f"- {a.action_type}: {str(a.tool_name or '')}" for a in actions])
        prompt = f"""
Проаналізуй список дій AI-агента і дай цій групі дій одну коротку назву (2-4 слова) українською мовою.
Назва має описувати суть етапу (наприклад: "Збір ринкових даних", "Аналіз логів", "Валідація результату").

Список дій:
{summary}

Назва:"""
        try:
            resp = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=20,
                temperature=0.0
            )
            return resp.choices[0].message.content.strip().strip('"')
        except:
            return "Опрацювання даних"

    def determine_node_type(self, actions: List[ActionLog]) -> str:
        """Визначає тип ноди на основі складу дій."""
        types = [a.action_type for a in actions]
        if "verification" in types: return "CRITIC"
        if "summary" in types: return "SUMMARY"
        if any(a.tool_name for a in actions): return "MAIN"
        return "UNIVERSAL"

    async def compile_incremental(self, current_nodes: List[Dict], new_actions: List[ActionLog], job_id: str) -> List[Dict]:
        """
        Додає нову ноду або оновлює існуючу на основі нових логів.
        Для простоти хакатону: кожна група дій у ReAct-кроці = 1 нода.
        """
        if not new_actions:
            return current_nodes

        label = await self.classify_batch_to_node_label(new_actions)
        node_type = self.determine_node_type(new_actions)
        
        new_node = {
            "id": f"node_{len(current_nodes)}",
            "label": label,
            "node_type": node_type,
            "actions": [asdict(a) for a in new_actions],
            "actions_count": len(new_actions),
            "status": "completed"
        }
        
        return current_nodes + [new_node]

```

**File: `engine/react_loop.py`**
```python
import json
import time
import asyncio
import os
from typing import List, Dict, Any
from groq import AsyncGroq
from tools.base_tool import BaseTool
from confluent_kafka import Producer
from vector_db.memory import QdrantMemory
from engine.consensus import triangulate
from engine.graph_compiler import GraphCompiler, ActionLog

class AgentEngine:
    """
    Повністю автономний рушій виконання. 
    Сам розбиває задачу на кроки, будує "Граф як Дзеркало Свідомості", 
    використовує Консиліум для рішень та стискає контекст (Context Compression).
    """
    def __init__(self, api_key: str, kafka_producer: Producer, memory: QdrantMemory, available_tools: Dict[str, BaseTool]):
        self.client = AsyncGroq(api_key=api_key)
        self.producer = kafka_producer
        self.memory = memory
        self.available_tools = available_tools
        self.topic_logs = "agent-steps"
        self.model = "llama-3.3-70b-versatile"
        self.fast_model = "llama-3.1-8b-instant"
        self.compiler = GraphCompiler(api_key=api_key)
        self.current_graph_nodes = []

    def _send_to_kafka(self, task_id: str, step_type: str, content: Any, status: str = "processing"):
        payload = {
            "task_id": task_id,
            "status": status,
            "step_type": step_type,
            "content": content,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
        try:
            self.producer.produce(self.topic_logs, key=task_id, value=json.dumps(payload).encode('utf-8'))
            self.producer.flush()
        except Exception as e:
            print(f"Kafka send error: {e}")

    def _emit_graph_update(self, task_id: str):
        """Emits the full compiled graph to a dedicated topic or as a special step."""
        self._send_to_kafka(task_id, "graph_update", {
            "nodes": self.current_graph_nodes,
            "edges": self._infer_edges()
        })

    def _infer_edges(self) -> List[Dict]:
        edges = []
        for i in range(len(self.current_graph_nodes) - 1):
            source = self.current_graph_nodes[i]["id"]
            target = self.current_graph_nodes[i+1]["id"]
            edges.append({
                "id": f"e-{source}-{target}",
                "source": source,
                "target": target,
                "animated": True
            })
        return edges

    async def verify_step_result(self, task: str, result: str) -> dict:
        """Separate LLM call to check result correctness."""
        try:
            resp = await self.client.chat.completions.create(
                model=self.fast_model,
                messages=[{
                    "role": "user",
                    "content": f"Task was: {task}\nResult: {result}\n\nIs this result correct and complete? List any errors or issues. Answer: PASS or FAIL, then explain."
                }],
                max_tokens=300
            )
            content = resp.choices[0].message.content
            passed = content.strip().upper().startswith("PASS")
            return {"passed": passed, "notes": content}
        except Exception as e:
            return {"passed": True, "notes": f"Verification failed (error): {e}"}

    async def summarize_step(self, task: str, result: str, verification: str) -> str:
        """Compress step result to ≤5 sentences for next iteration."""
        try:
            resp = await self.client.chat.completions.create(
                model=self.fast_model,
                messages=[{
                    "role": "user", 
                    "content": f"Summarize this step result in ≤5 sentences:\nTask: {task}\nResult: {result}\nVerification: {verification}"
                }],
                max_tokens=200
            )
            return resp.choices[0].message.content
        except Exception as e:
            return result[:500] + "..."

    async def _plan_steps(self, task_id: str, prompt: str) -> List[Dict[str, str]]:
        """Агент розбиває глобальну задачу на логічні кроки (Міні-Ноди)."""
        self._send_to_kafka(task_id, "thought", "Формую динамічний план дій...")
        
        # Using triangulation for planning as it's a critical decision
        plan_decision = await triangulate(
            task=f"Break this task into 2-4 logical steps. Return JSON array of {{'id': '...', 'label': '...', 'instruction': '...'}}.",
            context=f"Global Task: {prompt}. Available tools: {list(self.available_tools.keys())}"
        )
        
        try:
            # Try to extract JSON from the consensus response
            # Triangulate might return text with JSON inside
            start = plan_decision.find("[")
            end = plan_decision.rfind("]") + 1
            if start != -1 and end != -1:
                data = json.loads(plan_decision[start:end])
                return data
            return [{"id": "step_1", "label": "Виконання", "instruction": prompt}]
        except Exception as e:
            print(f"Plan parse error: {e}")
            return [{"id": "step_1", "label": "Виконання", "instruction": prompt}]

    async def run(self, task_id: str, prompt: str):
        """Головний автономний цикл (Live Tracing)."""
        print(f"🚀 Початок автономного виконання задачі: {task_id}")
        
        steps = await self._plan_steps(task_id, prompt)
        accumulated_summary = "Початок роботи."

        openai_tools = [t.to_openai_tool() for t in self.available_tools.values()]

        self.current_graph_nodes = [] # Reset for new run

        for step in steps:
            step_actions = [] # Actions for the current logical node
            step_id = step.get("id", f"step_{int(time.time())}")
            label = step.get("label", "Опрацювання")
            instruction = step.get("instruction", "")

            # Сигнал для Live Tracking на UI
            self._send_to_kafka(task_id, step_type="node_started", content={"node_id": step_id, "label": label}, status="processing")
            
            # Використовуємо Консиліум
            consensus_guidance = await triangulate(task=instruction, context=accumulated_summary)
            step_actions.append(ActionLog(
                timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                action_type="thought",
                input_data=instruction,
                output_data=consensus_guidance
            ))

            # ReAct цикл
            messages = [
                {"role": "system", "content": "Ти AI-виконавець. Використовуй інструменти. Відповідай українською."},
                {"role": "user", "content": f"Контекст: {accumulated_summary}\nПорада експертів: {consensus_guidance}\nТвоя задача: {instruction}"}
            ]

            full_result = ""
            for _ in range(5): 
                try:
                    response = await self.client.chat.completions.create(
                        model=self.model,
                        messages=messages,
                        tools=openai_tools,
                        tool_choice="auto",
                        temperature=0.1
                    )
                    msg = response.choices[0].message
                    messages.append(msg)

                    if msg.tool_calls:
                        for tc in msg.tool_calls:
                            t_name = tc.function.name
                            t_args = json.loads(tc.function.arguments)
                            
                            observation = ""
                            try:
                                if t_name in self.available_tools:
                                    observation = await self.available_tools[t_name].execute(**t_args)
                                else:
                                    observation = f"Помилка: Інструмент '{t_name}' не знайдено."
                            except Exception as e:
                                observation = f"Помилка інструменту: {e}"
                                
                            step_actions.append(ActionLog(
                                timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                action_type="tool_call",
                                tool_name=t_name,
                                input_data=t_args,
                                output_data=observation
                            ))
                            
                            self._send_to_kafka(task_id, "action", {"tool": t_name, "args": t_args})
                            self._send_to_kafka(task_id, "observation", observation)
                            messages.append({"role": "tool", "tool_call_id": tc.id, "name": t_name, "content": str(observation)})
                    else:
                        full_result = msg.content
                        break
                except Exception as e:
                    full_result = f"Error: {e}"
                    break

            # Mandatory Verification & Summarization
            verification = await self.verify_step_result(instruction, full_result)
            step_actions.append(ActionLog(
                timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                action_type="verification",
                output_data=verification["notes"]
            ))

            summary = await self.summarize_step(instruction, full_result, verification["notes"])
            step_actions.append(ActionLog(
                timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                action_type="summary",
                output_data=summary
            ))

            # Compile this batch of actions into a node
            self.current_graph_nodes = await self.compiler.compile_incremental(
                self.current_graph_nodes, 
                step_actions, 
                task_id
            )
            self._emit_graph_update(task_id)

            # Store in DB safely
            if self.memory:
                try:
                    self.memory.save_node_result(task_id, step_id, summary)
                except Exception as e:
                    print(f"Failed to save node result to memory: {e}")
            
            # Pass ONLY summary forward
            accumulated_summary += f"\n- {label}: {summary}"
            
            self._send_to_kafka(task_id, "final_answer", summary, status="processing")
            self._send_to_kafka(task_id, step_type="node_finished", content={"node_id": step_id}, status="processing")

        self._send_to_kafka(task_id, step_type="workflow_completed", content="Автономний запуск успішно завершено.", status="completed")
        print(f"✅ Задачу {task_id} виконано.")
        return accumulated_summary  # Return the final text to the HTTP response

```

**File: `workspace/custom_tools/custom_tool_v0.py`**
```python
from tools.base_tool import BaseTool
import urllib.request
import json

class CustomTool(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL для запиту"},
                "user_agent": {"type": "string", "description": "User-Agent для запиту"}
            },
            "required": ["url", "user_agent"]
        }
        super().__init__(
            name="custom_tool", 
            description="Інструмент для запиту з передачею User-Agent", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        url = kwargs.get("url")
        user_agent = kwargs.get("user_agent")
        req = urllib.request.Request(url, headers={"User-Agent": user_agent})
        response = urllib.request.urlopen(req)
        return response.read().decode("utf-8")
```

**File: `workspace/custom_tools/google_search_agent.py`**
```python
from tools.base_tool import BaseTool
import aiohttp
import json

class GoogleSearchAgent(BaseTool):
    def __init__(self):
        super().__init__()

    async def execute(self, **kwargs):
        query = kwargs.get('query')
        if not query:
            return None

        async with aiohttp.ClientSession() as session:
            params = {'q': query}
            async with session.get('https://www.google.com/search', params=params) as response:
                html = await response.text()
                links = []
                for line in html.split('\n'):
                    if 'href' in line:
                        link = line.split('href="')[1].split('"')[0]
                        if link.startswith('/url?q='):
                            link = link.split('/url?q=')[1].split('&sa=')[0]
                            links.append(link)
                            if len(links) == 3:
                                break
                curl_commands = [f'curl {link}' for link in links]
                return curl_commands
```

**File: `workspace/custom_tools/google_search_agent_v0.py`**
```python
from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class GoogleSearchAgent(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошуковий запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="google_search_agent", 
            description="Агент для пошуку в Google", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs["query"]
        url = f"https://www.google.com/search?q={query}"
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        response = urllib.request.urlopen(request)
        html = response.read().decode("utf-8")
        links = re.findall(r"<a href=\"(.*?)\"", html)
        curl_commands = []
        for link in links:
            if link.startswith("/url"):
                link = link.split("&")[0].replace("/url?q=", "")
                curl_command = f"curl {link}"
                curl_commands.append(curl_command)
        return "\n".join(curl_commands)
```

**File: `workspace/custom_tools/http_request_sender_v0.py`**
```python
from tools.base_tool import BaseTool
import urllib.request
import json

class HttpRequestSender(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL для запиту"},
                "method": {"type": "string", "description": "Метод запиту (GET, POST, PUT, DELETE)"},
                "user_agent": {"type": "string", "description": "User-Agent"},
                "data": {"type": "string", "description": "Дані для запиту"}
            },
            "required": ["url", "method", "user_agent"]
        }
        super().__init__(
            name="http_request_sender", 
            description="Інструмент для відправки HTTP-запитів з передачею User-Agent", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        url = kwargs.get("url")
        method = kwargs.get("method")
        user_agent = kwargs.get("user_agent")
        data = kwargs.get("data")

        req = urllib.request.Request(url, data=data.encode() if data else None)
        req.add_header("User-Agent", user_agent)
        req.method = method

        try:
            response = urllib.request.urlopen(req)
            return json.dumps({
                "status": response.getcode(),
                "reason": response.reason,
                "data": response.read().decode()
            })
        except Exception as e:
            return json.dumps({
                "error": str(e)
            })
```

**File: `workspace/custom_tools/search_agent.py`**
```python
from tools.base_tool import BaseTool
import urllib.request
import json
import re

class SearchAgent(BaseTool):
    def __init__(self):
        super().__init__()

    async def execute(self, **kwargs):
        query = kwargs.get('query')
        if not query:
            return []
        
        url = f"https://www.google.com/search?q={query}"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        html = response.read().decode('utf-8')
        
        links = re.findall(r'<a href="([^"]+)"', html)
        links = [link for link in links if link.startswith('http')]
        links = links[:3]
        
        curl_commands = []
        for link in links:
            curl_command = f"curl -X GET '{link}'"
            curl_commands.append(curl_command)
        
        return curl_commands
```

**File: `workspace/custom_tools/search_agent_v0.py`**
```python
from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class SearchAgent(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошуковий запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="search_agent", 
            description="Агент для виконання пошукових запитів", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs.get("query")
        url = f"https://www.google.com/search?q={query}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        links = re.findall(r'<a href="([^"]+)"', html)
        curl_links = [f"curl {link}" for link in links[:3]]
        return "\n".join(curl_links)
```

**File: `workspace/custom_tools/google_curl_agent_v0.py`**
```python
from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class GoogleCurlAgent(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошуковий запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="google_curl_agent", 
            description="Створення агента, який шукає в Google і генерує curl-запит на основі перших 3 сайтів, що трапляються", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs.get("query")
        url = f"https://www.google.com/search?q={query}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        links = re.findall(r"<a href=\"/url\?q=(.*?)&", html)
        curl_commands = []
        for link in links[:3]:
            curl_commands.append(f"curl {link}")
        return "\n".join(curl_commands)
```

**File: `workspace/custom_tools/агент_для_пошуку_v_gugli_v0.py`**
```python
from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class АгентДляПошукуVGugli(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошукова запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="агент_для_пошуку_v_gugli", 
            description="Агент для пошуку в Google та генерації команди curl", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs["query"]
        url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
        }
        req = urllib.request.Request(url, headers=headers)
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        links = re.findall(r"<a href=\"(.*?)\"", html)
        curl_commands = []
        for link in links:
            if link.startswith("http"):
                curl_command = f"curl -X GET '{link}'"
                curl_commands.append(curl_command)
        return "\n".join(curl_commands)
```

**File: `workspace/custom_tools/агент_для_гугл_пошуку_v0.py`**
```python
from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class АгентДляГуглПошуку(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошукова запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="агент_для_гугл_пошуку", 
            description="Агент для пошуку в Google та генерації curl-запиту", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs["query"]
        url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        req = urllib.request.Request(url, headers=headers)
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        curl_command = f"curl -X GET '{url}' -H 'User-Agent: {headers['User-Agent']}'"
        return curl_command
```

**File: `workspace/custom_tools/агент_для_гугла_v0.py`**
```python
from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class АгентДляГугла(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошуковий запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="агент_для_гугла", 
            description="Агент для пошуку в Google та генерації команди curl", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs.get("query")
        url = f"https://www.google.com/search?q={urllib.request.quote(query)}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        req = urllib.request.Request(url, headers=headers)
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        links = re.findall(r"<a href=\"(.*?)\"", html)
        curl_commands = []
        for link in links:
            if link.startswith("/url"):
                link = link.split("&")[0].replace("/url?q=", "")
                curl_command = f"curl -X GET '{link}'"
                curl_commands.append(curl_command)
        return "\n".join(curl_commands)
```

**File: `backend/logger.py`**
```python
import logging
import json
import os
from datetime import datetime
from typing import Any, Dict, Optional

class EventLogger:
    """
    Centralized logger for NEXUS IDE events.
    Supports file logging and console output with structured formatting.
    """
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = log_dir
        os.makedirs(self.log_dir, exist_ok=True)
        
        # Setup standard logging
        self.logger = logging.getLogger("NexusEventLogger")
        self.logger.setLevel(logging.INFO)
        
        # Prevent duplicate handlers if re-initialized
        if not self.logger.handlers:
            # Console Handler
            console_handler = logging.StreamHandler()
            console_formatter = logging.Formatter(
                '%(asctime)s | %(levelname)s | %(message)s'
            )
            console_handler.setFormatter(console_formatter)
            self.logger.addHandler(console_handler)
            
            # File Handler (Main Log)
            file_handler = logging.FileHandler(
                os.path.join(self.log_dir, "nexus_events.log"),
                encoding="utf-8"
            )
            file_formatter = logging.Formatter(
                '%(asctime)s | %(levelname)s | %(message)s'
            )
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)

    def _format_event(self, category: str, action: str, details: Optional[Dict[str, Any]] = None) -> str:
        event_data = {
            "timestamp": datetime.now().isoformat(),
            "category": category,
            "action": action,
            "details": details or {}
        }
        return json.dumps(event_data, ensure_ascii=False)

    def log_event(self, category: str, action: str, details: Optional[Dict[str, Any]] = None, level: int = logging.INFO):
        """Generic event logger"""
        message = self._format_event(category, action, details)
        self.logger.log(level, message)

    def log_fs_event(self, action: str, path: str, success: bool = True, error: Optional[str] = None):
        """Helper for File System events"""
        details = {"path": path, "success": success}
        if error:
            details["error"] = error
        self.log_event("FS", action, details, logging.INFO if success else logging.ERROR)

    def log_api_event(self, method: str, endpoint: str, status_code: int, details: Optional[Dict[str, Any]] = None):
        """Helper for API Request events"""
        details = details or {}
        details.update({"method": method, "endpoint": endpoint, "status_code": status_code})
        self.log_event("API", f"{method} {endpoint}", details)

    def log_workflow_event(self, action: str, job_id: Optional[str] = None, details: Optional[Dict[str, Any]] = None):
        """Helper for Workflow execution events"""
        details = details or {}
        if job_id:
            details["job_id"] = job_id
        self.log_event("WORKFLOW", action, details)

    def log_error(self, context: str, error: Exception, details: Optional[Dict[str, Any]] = None):
        """Helper for general error logging"""
        details = details or {}
        details.update({"error_type": type(error).__name__, "error_msg": str(error)})
        self.log_event("ERROR", context, details, logging.ERROR)

# Global instance
nexus_logger = EventLogger()

```

**File: `backend/kafka_producer.py`**
```python
import json
import logging
import os
from confluent_kafka import Producer

# Setup basic logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Kafka configuration
kafka_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
conf = {
    'bootstrap.servers': kafka_servers,
    'client.id': 'nexus-orchestrator'
}

# Initialize producer
try:
    producer = Producer(conf)
except Exception as e:
    logger.error(f"Failed to initialize Kafka producer: {e}")
    producer = None

def delivery_report(err, msg):
    if err is not None:
        logger.error(f"Message delivery failed: {err}")
    else:
        logger.info(f"Message delivered to {msg.topic()} [{msg.partition()}]")

def emit_event(event_type: str, agent_id: str):
    if producer is None:
        logger.warning(f"Kafka producer not initialized. Skipping event: {event_type} for {agent_id}")
        return

    payload = {
        "event": event_type,
        "agent_id": agent_id
    }
    
    try:
        producer.produce(
            'agent_events', 
            key=agent_id, 
            value=json.dumps(payload), 
            callback=delivery_report
        )
        producer.flush()
    except Exception as e:
        logger.error(f"Error emitting Kafka event: {e}")

```

**File: `backend/models.py`**
```python
from pydantic import BaseModel
from typing import List, Dict, Any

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
    skills: List[str]
    inputs: List[str]
    outputs: List[str]

class WorkflowExecute(BaseModel):
    config_path: str

class ChatRequest(BaseModel):
    message: str
    context_file: str = None
    context_content: str = None
    history: List[Dict[str, Any]] = []

```

**File: `backend/main.py`**
```python
import os
import json
import logging
import sys
import uuid
import asyncio
import yaml
import secrets
from typing import List, Dict
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, status, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from confluent_kafka import Producer, Consumer
from groq import AsyncGroq
from dotenv import load_dotenv

load_dotenv()

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from vector_db.tool_registry import ToolRegistry
from vector_db.memory import QdrantMemory
from tools.web_search import WebSearchTool
from tools.file_system import FileSystemTool
from tools.python_executor import PythonExecutorTool
from tools.http_request import HttpTool
from backend.logger import nexus_logger
from backend.models import WorkflowExecute, ChatRequest

# Import Engines for Synchronous Backend
from engine.copilot import CopilotEngine
from engine.tool_generator import ToolGenerator
from engine.dag_orchestrator import DagOrchestrator
from engine.react_loop import AgentEngine

CONFIG_DIR = "./backend/configs"
WORKSPACE_DIR = "./backend/workspace"
STATIC_DIR = "./backend/static"

WORKFLOW_STATUSES = {} # job_id -> {status, active_nodes, logs}
COPILOT_EVENTS: Dict[str, asyncio.Event] = {}
COPILOT_RESPONSES: Dict[str, str] = {}

kafka_producer = Producer({'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")})

os.makedirs(CONFIG_DIR, exist_ok=True)
os.makedirs(WORKSPACE_DIR, exist_ok=True)
os.makedirs(STATIC_DIR, exist_ok=True)

# Initialize Tooling & Memory
qdrant_host = os.getenv("QDRANT_HOST", "localhost")
qdrant_port = int(os.getenv("QDRANT_PORT", 6333))

tool_registry = ToolRegistry(host=qdrant_host, port=qdrant_port)
memory = QdrantMemory(host=qdrant_host, port=qdrant_port)

api_key = os.getenv("GROQ_API_KEY")
groq_client = AsyncGroq(api_key=api_key)

# Setup Base Tools
tools_dict = {
    "web_search": WebSearchTool(),
    "file_system": FileSystemTool(),
    "python_executor": PythonExecutorTool(),
    "http_request": HttpTool()
}

# Initialize Engines directly in Backend for Synchronous Response
tool_gen = ToolGenerator(api_key=api_key, tool_registry=tool_registry)
copilot = CopilotEngine(api_key=api_key, tool_generator=tool_gen)
# Worker-like engine for async triggers from backend NOW HAS MEMORY AND TOOLS
agent_engine = AgentEngine(api_key=api_key, kafka_producer=kafka_producer, memory=memory, available_tools=tools_dict)
orchestrator = DagOrchestrator(agent_engine=agent_engine, tool_generator=tool_gen, tool_registry=tool_registry)

async def guardrail_check(user_input: str) -> dict:
    try:
        response = await groq_client.chat.completions.create(
            model="meta-llama/llama-prompt-guard-2-86m",
            messages=[{"role": "user", "content": user_input}]
        )
        label = response.choices[0].message.content.strip().upper()
        is_unsafe = "INJECTION" in label or "JAILBREAK" in label
        return {"safe": not is_unsafe, "label": label}
    except Exception as e:
        print(f"Guardrail Bypass (Error: {e})")
        return {"safe": True, "label": "BYPASS"}

async def listen_to_agent_steps():
    conf = {
        'bootstrap.servers': os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"),
        'group.id': f'fastapi-bridge-{uuid.uuid4().hex[:4]}',
        'auto.offset.reset': 'latest'
    }
    consumer = Consumer(conf)
    # We only listen to agent-steps now, copilot-responses is synchronous
    consumer.subscribe(['agent-steps'])
    
    try:
        while True:
            try:
                msg = await asyncio.to_thread(consumer.poll, 0.5)
                if msg is None: continue
                if msg.error(): continue
                
                payload = json.loads(msg.value().decode('utf-8'))
                task_id = payload.get("task_id")
                if not task_id: continue

                if task_id not in WORKFLOW_STATUSES:
                    WORKFLOW_STATUSES[task_id] = {"status": "processing", "active_nodes": [], "logs": [], "job_id": task_id}
                
                step_type = payload.get("step_type")
                content = payload.get("content")

                if step_type == "node_started":
                    n_id = content.get("node_id") if isinstance(content, dict) else None
                    if n_id and n_id not in WORKFLOW_STATUSES[task_id]["active_nodes"]:
                        WORKFLOW_STATUSES[task_id]["active_nodes"].append(n_id)
                elif step_type == "node_finished":
                    n_id = content.get("node_id") if isinstance(content, dict) else None
                    if n_id in WORKFLOW_STATUSES[task_id]["active_nodes"]:
                        WORKFLOW_STATUSES[task_id]["active_nodes"].remove(n_id)
                elif step_type == "workflow_completed":
                    WORKFLOW_STATUSES[task_id]["status"] = "completed"
                    WORKFLOW_STATUSES[task_id]["active_nodes"] = []
                elif step_type in ["error", "workflow_failed"]:
                    WORKFLOW_STATUSES[task_id]["status"] = "failed"
                
                WORKFLOW_STATUSES[task_id]["logs"].append(payload)
            except Exception as e:
                await asyncio.sleep(1)
    finally:
        consumer.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    asyncio.create_task(listen_to_agent_steps())
    yield

app = FastAPI(title="NEXUS IDE Orchestrator Backend", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# --- Workspace API ---
def get_safe_path(p):
    abs_w = os.path.abspath(WORKSPACE_DIR)
    abs_r = os.path.abspath(os.path.join(abs_w, p))
    if not abs_r.startswith(abs_w): raise HTTPException(status_code=403)
    return abs_r

@app.get("/api/v1/workspace/tree")
async def get_tree():
    def walk(p):
        return {"name": os.path.basename(p), "type": "dir", "children": [walk(os.path.join(p, c)) for c in os.listdir(p)]} if os.path.isdir(p) else {"name": os.path.basename(p), "type": "file"}
    return [walk(os.path.join(WORKSPACE_DIR, c)) for c in os.listdir(WORKSPACE_DIR)]

@app.get("/api/v1/workspace/file")
async def get_file(path: str):
    with open(get_safe_path(path), "r") as f: return {"content": f.read()}

@app.put("/api/v1/workspace/file")
async def update_file(p: dict):
    with open(get_safe_path(p['path']), "w") as f: f.write(p.get('content', ''))
    return {"status": "ok"}

# --- Synchronous Copilot Chat (FIX 1) ---
@app.post("/api/v1/copilot/chat")
async def copilot_chat(data: ChatRequest):
    safety = await guardrail_check(data.message)
    if not safety["safe"]:
        raise HTTPException(status_code=400, detail=f"Safety Filter Blocked: {safety['label']}")

    try:
        # Call copilot directly (Synchronous from Backend perspective)
        response = await copilot.chat(
            message=data.message,
            active_file=data.context_file or "",
            file_content=data.context_content or "",
            history=data.history or []
        )
        
        if "ACTION_TRIGGER_EXECUTION:" in response:
            parts = response.split("ACTION_TRIGGER_EXECUTION:")
            prefix_msg = parts[0].strip()
            task_desc = parts[1].strip()
            task_id = str(uuid.uuid4())
            
            # Start background worker via Kafka
            kafka_producer.produce('agent-tasks', value=json.dumps({
                "task_id": task_id, 
                "task_description": task_desc
            }).encode('utf-8'))
            kafka_producer.flush()

            # Include any previous messages (like "Tool generated successfully")
            base_text = f"{prefix_msg}\n\n" if prefix_msg else ""
            
            return {
                "text": f"{base_text}🚀 План затверджено! Починаю генерацію агента.\n\n**[Тестовий Віджет (Alpha)](http://localhost:8000/api/v1/widget/{task_id})**\n\n*Граф виконання будується на панелі зліва...*"
            }

        return {"text": response}
    except Exception as e:
        print(f"Copilot Chat Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/agent/{job_id}/chat")
async def agent_runtime_chat(job_id: str, data: ChatRequest):
    try:
        # Trigger the actual agent execution. This builds the graph and uses tools!
        result = await agent_engine.run(task_id=job_id, prompt=data.message)
        return {"text": result}
    except Exception as e:
        return {"text": f"Критична помилка агента: {str(e)}"}

# --- Compatibility Endpoint (FIX 4) ---
@app.post("/api/v1/orchestrator/run")
async def orchestrator_run(data: dict):
    """Mock endpoint to prevent UI crashes if still called."""
    return {
        "status": "ok",
        "message": "Compatibility mode active",
        "yaml_graph": "name: compatibility_mock\nnodes: []\nedges: []"
    }

@app.get("/api/v1/tools")
async def get_tools():
    results, _ = tool_registry.client.scroll(collection_name=tool_registry.collection_name, limit=100)
    return [res.payload for res in results]

@app.post("/api/v1/agents/{agent_id}/deploy")
async def deploy_agent(agent_id: str):
    api_key = f"nxs_live_{secrets.token_urlsafe(24)}"
    return {
        "api_key": api_key,
        "api_endpoint": "/api/v1/copilot/chat",
        "iframe_code": f'<iframe src="http://localhost:8000/api/v1/widget/{agent_id}" width="400" height="600"></iframe>',
        "widget_script": f'<script src="http://localhost:8000/static/widget.js" data-agent="{agent_id}"></script>'
    }

# --- SSE Streaming ---
@app.get("/api/v1/stream/{job_id}")
async def stream_job_events(job_id: str, request: Request):
    async def event_generator():
        last_log_idx = 0
        while True:
            if await request.is_disconnected(): break
            if job_id in WORKFLOW_STATUSES:
                status_data = WORKFLOW_STATUSES[job_id]
                current_logs = status_data.get("logs", [])
                if len(current_logs) > last_log_idx:
                    for i in range(last_log_idx, len(current_logs)):
                        log_item = current_logs[i]
                        # CRITICAL: Forward graph_update correctly to frontend
                        if log_item.get("step_type") == "graph_update":
                            yield f"data: {json.dumps({'event': 'graph_update', 'payload': log_item.get('content')})}\n\n"
                        else:
                            yield f"data: {json.dumps({'event': 'log', 'payload': log_item})}\n\n"
                    last_log_idx = len(current_logs)
                yield f"data: {json.dumps({'event': 'status_update', 'payload': status_data.get('status')})}\n\n"
            await asyncio.sleep(1)
    return StreamingResponse(event_generator(), media_type="text/event-stream")

# --- WIDGET API ---
@app.get("/api/v1/widget/{job_id}", response_class=HTMLResponse)
async def get_widget(job_id: str):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NEXUS Agent Workspace</title>
    <style>
        body {{ margin: 0; padding: 0; background-color: #0A0A0E; color: white; font-family: ui-sans-serif, system-ui, sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; }}
        .chat-container {{ width: 100%; max-width: 450px; height: 100vh; max-height: 700px; background: #0f172a; border: 1px solid #334155; border-radius: 12px; display: flex; flex-direction: column; overflow: hidden; box-shadow: 0 10px 25px rgba(0,0,0,0.5); }}
        .chat-header {{ font-weight: bold; padding: 15px 20px; background: #1e293b; border-bottom: 1px solid #334155; display: flex; align-items: center; font-size: 14px; letter-spacing: 1px; }}
        .status-dot {{ width: 8px; height: 8px; background: #3b82f6; border-radius: 50%; margin-right: 10px; box-shadow: 0 0 10px #3b82f6; animation: pulse 2s infinite; }}
        .chat-box {{ flex: 1; overflow-y: auto; padding: 20px; display: flex; flex-direction: column; gap: 12px; background: rgba(0,0,0,0.2); }}
        .input-area {{ display: flex; gap: 10px; padding: 15px; background: #1e293b; border-top: 1px solid #334155; }}
        .input-area input {{ flex: 1; background: #0A0A0E; border: 1px solid #334155; border-radius: 8px; padding: 12px; color: white; font-size: 14px; outline: none; transition: border-color 0.2s; }}
        .input-area input:focus {{ border-color: #3b82f6; }}
        .input-area button {{ background: #3b82f6; border: none; border-radius: 8px; padding: 0 20px; color: white; cursor: pointer; font-weight: bold; transition: background 0.2s; }}
        .input-area button:hover {{ background: #2563eb; }}
        .msg {{ padding: 12px 16px; border-radius: 12px; max-width: 85%; font-size: 14px; line-height: 1.5; word-wrap: break-word; }}
        .msg.user {{ background: rgba(255,255,255,0.05); color: #e2e8f0; align-self: flex-end; border-bottom-right-radius: 4px; }}
        .msg.agent {{ background: rgba(59,130,246,0.1); color: #93c5fd; align-self: flex-start; border-bottom-left-radius: 4px; border: 1px solid rgba(59,130,246,0.2); }}
        @keyframes pulse {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0.5; }} 100% {{ opacity: 1; }} }}
    </style>
</head>
<body>
    <div class="chat-container">
        <div class="chat-header"><span class="status-dot"></span>NEXUS DEPLOYED AGENT</div>
        <div id="chat-box" class="chat-box">
            <div class="msg agent">System Online. Agent <b>{job_id[:8]}</b> is ready for your requests.</div>
        </div>
        <div class="input-area">
            <input id="chat-input" placeholder="Введіть запит агенту..." onkeypress="if(event.key === 'Enter') sendMsg()">
            <button onclick="sendMsg()">Send</button>
        </div>
    </div>
    <script>
        async function sendMsg() {{
            const i = document.getElementById('chat-input');
            const b = document.getElementById('chat-box');
            const val = i.value.trim(); if(!val) return;
            
            b.innerHTML += `<div class="msg user">${{val}}</div>`;
            i.value = '';
            b.scrollTop = b.scrollHeight;
            
            try {{
                const res = await fetch('/api/v1/agent/{job_id}/chat', {{
                    method: 'POST',
                    headers: {{'Content-Type': 'application/json'}},
                    body: JSON.stringify({{message: val, history: []}})
                }});
                const data = await res.json();
                b.innerHTML += `<div class="msg agent">${{data.text || data}}</div>`;
            }} catch(e) {{
                b.innerHTML += `<div class="msg agent" style="color:#ef4444">Помилка з'єднання з бекендом</div>`;
            }}
            b.scrollTop = b.scrollHeight;
        }}
    </script>
</body>
</html>"""

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

```

**File: `backend/static/widget.js`**
```javascript
// Standalone JS (NO React, NO dependencies) that renders a chat widget
(function() {
    const agentId = document.currentScript.getAttribute('data-agent');
    const apiKey = document.currentScript.getAttribute('data-key');
    // Using absolute URL for demo, in production it would be the domain of the NEXUS platform
    const apiEndpoint = 'http://localhost:8000/api/v1/agent/' + agentId + '/chat';

    // Create widget elements
    const container = document.createElement('div');
    container.id = 'nexus-widget-container';
    container.style.cssText = 'position:fixed;bottom:20px;right:20px;z-index:9999;font-family:sans-serif;';
    
    const button = document.createElement('div');
    button.innerHTML = '💬';
    button.style.cssText = 'width:60px;height:60px;background:#3b82f6;border-radius:50%;display:flex;align-items:center;justify-content:center;color:white;font-size:30px;cursor:pointer;box-shadow:0 5px 15px rgba(0,0,0,0.3);transition: transform 0.2s;';
    button.onmouseover = () => button.style.transform = 'scale(1.1)';
    button.onmouseout = () => button.style.transform = 'scale(1)';
    
    const chatWindow = document.createElement('div');
    chatWindow.style.cssText = 'display:none;width:350px;height:500px;background:#0f172a;border:1px solid #334155;border-radius:12px;flex-direction:column;overflow:hidden;box-shadow:0 10px 25px rgba(0,0,0,0.5);margin-bottom:15px;';
    
    chatWindow.innerHTML = `
        <div style="background:#1e293b;padding:15px;font-weight:bold;color:white;border-bottom:1px solid #334155;display:flex;justify-content:space-between;align-items:center;">
            <span>NEXUS AGENT</span>
            <span id="nexus-close" style="cursor:pointer;opacity:0.5;font-size:20px;">✕</span>
        </div>
        <div id="nexus-messages" style="flex:1;overflow-y:auto;padding:15px;color:#e2e8f0;font-size:14px;background:rgba(0,0,0,0.2);"></div>
        <div style="padding:15px;background:#1e293b;display:flex;gap:10px;">
            <input id="nexus-input" style="flex:1;background:#0f172a;border:1px solid #334155;border-radius:6px;padding:8px;color:white;outline:none;" placeholder="Type a message...">
            <button id="nexus-send" style="background:#3b82f6;border:none;border-radius:6px;padding:0 15px;color:white;cursor:pointer;font-weight:bold;">Send</button>
        </div>
    `;
    
    container.appendChild(chatWindow);
    container.appendChild(button);
    document.body.appendChild(container);
    
    const messagesDiv = chatWindow.querySelector('#nexus-messages');
    const input = chatWindow.querySelector('#nexus-input');
    const sendBtn = chatWindow.querySelector('#nexus-send');
    const closeBtn = chatWindow.querySelector('#nexus-close');
    
    button.onclick = () => {
        chatWindow.style.display = chatWindow.style.display === 'none' ? 'flex' : 'none';
        if (chatWindow.style.display === 'flex') input.focus();
    };
    
    closeBtn.onclick = () => {
        chatWindow.style.display = 'none';
    };
    
    async function sendMessage() {
        const text = input.value.trim();
        if (!text) return;
        
        appendMessage('user', text);
        input.value = '';
        
        try {
            const res = await fetch(apiEndpoint, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message: text, context_file: "", context_content: "", history: [] })
            });
            const data = await res.json();
            appendMessage('model', data.text || 'Error: No response');
        } catch (e) {
            appendMessage('model', 'Error: Connection failed');
        }
    }
    
    function appendMessage(role, text) {
        const msg = document.createElement('div');
        msg.style.marginBottom = '12px';
        msg.style.color = role === 'user' ? '#94a3b8' : '#3b82f6';
        msg.innerHTML = `<strong style="font-size:12px;">${role === 'user' ? 'YOU' : 'NEXUS'}</strong> <div style="margin-top:4px;background:${role === 'user' ? 'rgba(255,255,255,0.05)' : 'rgba(59,130,246,0.1)'};padding:8px;border-radius:8px;">${text}</div>`;
        messagesDiv.appendChild(msg);
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
    }
    
    sendBtn.onclick = sendMessage;
    input.onkeypress = (e) => { if(e.key === 'Enter') sendMessage(); };

    // Initial message
    appendMessage('model', 'Hello! I am your custom NEXUS agent. How can I help you today?');
})();

```

**File: `k8s/frontend-deployment.yaml`**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nexus-frontend
  labels:
    app: nexus-frontend
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nexus-frontend
  template:
    metadata:
      labels:
        app: nexus-frontend
    spec:
      containers:
      - name: nexus-frontend
        image: nexus-frontend:latest
        imagePullPolicy: IfNotPresent
        ports:
        - containerPort: 80
        env:
        - name: VITE_API_BASE_URL
          value: "http://localhost:8000/api/v1" # Configure this in k8s configmap for production

```

**File: `k8s/frontend-service.yaml`**
```yaml
apiVersion: v1
kind: Service
metadata:
  name: nexus-frontend-service
spec:
  type: ClusterIP
  selector:
    app: nexus-frontend
  ports:
    - protocol: TCP
      port: 80
      targetPort: 80

```

**File: `src/index.css`**
```css
@tailwind base;
@tailwind components;
@tailwind utilities;

:root {
  color-scheme: dark;
}

body {
    background-color: #0A0A0E;
    color: #D1D5DB; /* text-gray-300 */
    margin: 0;
    font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, "Noto Sans", sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji";
}

.grid-bg {
    background-image:
        linear-gradient(to right, rgba(255,255,255,0.02) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(255,255,255,0.02) 1px, transparent 1px);
    background-size: 40px 40px;
}

.glass-panel {
    background-color: rgba(255, 255, 255, 0.02);
    border-color: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);
}

.node-block {
    background-color: rgba(15, 15, 20, 0.8);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
}

/* Custom Scrollbar for dark theme */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.1); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: rgba(255,255,255,0.2); }

```

**File: `src/main.jsx`**
```text
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)

```

**File: `src/App.jsx`**
```text
import React from 'react'
import Sidebar from './components/layout/Sidebar'
import CopilotPanel from './components/layout/CopilotPanel'
import ProjectDashboard from './components/layout/ProjectDashboard'
import useStore from './store/useStore'
import FlowCanvas from './components/flow/FlowCanvas'
import { clsx } from 'clsx'

function App() {
  const { notifications, activeProjectId } = useStore()

  // If no project is active, show the Dashboard
  if (!activeProjectId) {
    return (
      <div className="h-screen w-full select-none bg-[#0A0A0E] overflow-hidden">
        <ProjectDashboard />
        
        {/* Toast Notifications */}
        <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 z-50 flex flex-col items-center space-y-2 pointer-events-none">
          {notifications.map((n) => (
            <div key={n.id} className={clsx(
              "px-4 py-2 rounded-md shadow-lg font-mono text-xs text-white",
              n.type === 'error' ? "bg-red-500/80 border border-red-400" :
              n.type === 'success' ? "bg-green-500/80 border border-green-400" :
              "bg-blue-500/80 border border-blue-400"
            )}>
               {n.message}
            </div>
          ))}
        </div>
      </div>
    );
  }

  // Workspace View
  return (
    <div className="flex h-screen w-full overflow-hidden select-none bg-[#0A0A0E] text-sm text-gray-300 relative">
      {/* Sidebar - Fixed width w-64 */}
      <aside className="w-64 shrink-0 flex flex-col border-r border-white/[0.05] z-10">
        <Sidebar />
      </aside>

      {/* Main Content - Flexible flex-1 relative */}
      <main className="flex-1 relative overflow-hidden bg-[#0A0A0E]">
        <div className="absolute inset-0">
          <FlowCanvas />
        </div>
      </main>

      {/* CopilotPanel - Fixed width w-[340px] shrink-0 */}
      <aside className="w-[340px] shrink-0 flex flex-col border-l border-white/[0.05] z-10">
        <CopilotPanel />
      </aside>
      
      {/* Toast Notifications */}
      <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 z-50 flex flex-col items-center space-y-2 pointer-events-none">
        {notifications?.map((n) => (
          <div key={n.id} className={clsx(
            "px-4 py-2 rounded-md shadow-lg font-mono text-xs text-white",
            n.type === 'error' ? "bg-red-500/80 border border-red-400" :
            n.type === 'success' ? "bg-green-500/80 border border-green-400" :
            "bg-blue-500/80 border border-blue-400"
          )}>
             {n.message}
          </div>
        ))}
      </div>
    </div>
  )
}

export default App

```

**File: `src/api/client.js`**
```javascript
import axios from 'axios';
import useStore from '../store/useStore';

const apiClient = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
});

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    const store = useStore.getState();
    if (error.response) {
      let detail = error.response.data?.detail || error.message;
      if (typeof detail === 'object') {
        detail = JSON.stringify(detail);
      }
      const msg = `API Error: [${error.response.status}] ${detail}`;
      console.error(msg);
      store.addNotification(msg, 'error');
    } else {
      console.error('API Error: Network or CORS issue', error.message);
      store.addNotification('Network or CORS issue. Ensure FastAPI is running on port 8000.', 'error');
    }
    return Promise.reject(error);
  }
);

export default apiClient;

```

**File: `src/api/services.js`**
```javascript
import apiClient from './client';

export const WorkspaceAPI = {
  getTree: async () => {
    const response = await apiClient.get('/workspace/tree');
    return response.data;
  },
  getFile: async (path) => {
    const response = await apiClient.get(`/workspace/file`, { params: { path } });
    return response.data;
  },
  updateFile: async (path, content) => {
    const response = await apiClient.put('/workspace/file', { path, content });
    return response.data;
  },
  createFile: async (path, is_folder) => {
    // Assuming the backend expects path and a boolean indicating if it's a folder
    const response = await apiClient.post('/workspace/file', { path, is_folder });
    return response.data;
  },
  deleteFile: async (path) => {
    const response = await apiClient.delete('/workspace/file', { params: { path } });
    return response.data;
  }
};

export const CopilotAPI = {
  chat: async (message, context_file, context_content, history = []) => {
    const response = await apiClient.post('/copilot/chat', {
      message,
      context_file,
      context_content,
      history
    });
    return response.data;
  },
  getTools: async () => {
    const response = await apiClient.get('/tools');
    return response.data;
  }
};

export const WorkflowAPI = {
  execute: async (config_path) => {
    const response = await apiClient.post('/workflow/execute', { config_path });
    return response.data;
  },
  getStatus: async (job_id) => {
    const response = await apiClient.get(`/workflow/status/${job_id}`);
    return response.data;
  }
};

```

**File: `src/components/flow/FlowCanvas.jsx`**
```text
import React, { useCallback, useRef } from 'react';
import ReactFlow, { Background, ReactFlowProvider } from 'reactflow';
import 'reactflow/dist/style.css';
import useStore from '../../store/useStore';
import UniversalAgentNode from './nodes/UniversalAgentNode';

const nodeTypes = {
  customNode: UniversalAgentNode,
};

const FlowCanvasInner = () => {
  const reactFlowWrapper = useRef(null);

  const nodes = useStore((state) => state.nodes) || [];
  const edges = useStore((state) => state.edges) || [];
  const onNodesChange = useStore((state) => state.onNodesChange);
  const onEdgesChange = useStore((state) => state.onEdgesChange);

  const setSelectedNode = useStore((state) => state.setSelectedNode);
  const setSelectedEdge = useStore((state) => state.setSelectedEdge);

  const onNodeClick = useCallback((event, node) => {
    if (typeof setSelectedNode === 'function') setSelectedNode(node.id);
  }, [setSelectedNode]);

  const onEdgeClick = useCallback((event, edge) => {
    if (typeof setSelectedEdge === 'function') setSelectedEdge(edge.id);
  }, [setSelectedEdge]);

  const onPaneClick = useCallback(() => {
    useStore.setState({ selectedNodeData: null, selectedEdgeData: null });
  }, []);

  return (
    <div className="w-full h-full relative" ref={reactFlowWrapper}>
      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        onNodeClick={onNodeClick}
        onEdgeClick={onEdgeClick}
        onPaneClick={onPaneClick}
        nodeTypes={nodeTypes}
        fitView
        className="z-10"
      >
        <Background color="rgba(255,255,255,0.02)" gap={40} />
      </ReactFlow>
    </div>
  );
};

const FlowCanvas = () => (
    <ReactFlowProvider>
        <FlowCanvasInner />
    </ReactFlowProvider>
);

export default FlowCanvas;
```

**File: `src/components/flow/nodes/CriticNode.jsx`**
```text
import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical } from 'lucide-react';

const CriticNode = ({ data }) => {
  return (
    <div className="border rounded-2xl p-4 transition-all duration-300 cursor-move group node-block"
         style={{ 
           width: 240, 
           borderColor: '#ef4444', 
           boxShadow: '0 0 30px -5px rgba(239,68,68,0.25), inset 0 0 10px -5px rgba(239,68,68,0.12)' 
         }}>
      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#ef4444' }} />
      
      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="text-[10px] uppercase tracking-widest font-semibold" style={{ color: '#ef4444' }}>Guardrail</div>
          <div className="text-white text-sm font-medium mt-0.5">{data.label || 'EXCEPTION_CHECKER'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-gray-400 group-hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      <div className="space-y-2 text-xs text-gray-400">
        <div className="flex flex-col gap-2">
          <div className="text-gray-400 leading-snug">
            Validates output against execution rules. Throws exception if memory leak detected.
          </div>
          <div className="flex justify-between items-center text-[10px] font-mono border-t border-white/[0.05] pt-2 mt-1">
            <span className="text-gray-500">Status</span>
            <span className="text-[#ef4444] font-bold">ERROR_CAUGHT</span>
          </div>
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#ef4444' }} />
    </div>
  );
};

export default memo(CriticNode);

```

**File: `src/components/flow/nodes/MainNode.jsx`**
```text
import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical } from 'lucide-react';

const MainNode = ({ data }) => {
  return (
    <div className="border rounded-2xl p-4 transition-all duration-300 cursor-move group hover:border-opacity-50 node-block"
         style={{ width: 250, borderColor: 'rgba(255,255,255,0.05)' }}>
      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#10b981' }} />
      
      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="text-[10px] uppercase tracking-widest font-semibold" style={{ color: '#10b981' }}>Orchestrator</div>
          <div className="text-white text-sm font-medium mt-0.5">{data.label || 'MAIN_ROUTER'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-gray-400 group-hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      <div className="space-y-2 text-xs text-gray-400">
        <div className="bg-black/30 p-2 rounded text-gray-300 font-mono text-[11px] border border-white/[0.02]">
          model: {data.model || 'gemini-2.5-flash'}<br/>
          tokens_out: 4096
        </div>
        <div className="flex items-center text-[#10b981] mt-2 bg-[#10b981]/10 px-2 py-1 rounded w-fit border border-[#10b981]/20">
          <span className="w-1.5 h-1.5 rounded-full bg-[#10b981] animate-pulse mr-2"></span>
          Listening...
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#10b981' }} />
    </div>
  );
};

export default memo(MainNode);

```

**File: `src/components/flow/nodes/SummaryNode.jsx`**
```text
import React, { memo } from 'react';
import { Handle, Position } from 'reactflow';
import { MoreVertical } from 'lucide-react';

const SummaryNode = ({ data }) => {
  return (
    <div className="border rounded-2xl p-4 transition-all duration-300 cursor-move group hover:border-opacity-50 node-block"
         style={{ width: 220, borderColor: 'rgba(255,255,255,0.05)' }}>
      <Handle type="target" position={Position.Left} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#eab308' }} />
      
      <div className="flex justify-between items-start mb-4">
        <div>
          <div className="text-[10px] uppercase tracking-widest font-semibold" style={{ color: '#eab308' }}>Reflector</div>
          <div className="text-white text-sm font-medium mt-0.5">{data.label || 'SUMMARY_AGENT'}</div>
        </div>
        <div className="p-1 rounded bg-white/[0.05] text-gray-400 group-hover:text-white transition-colors cursor-pointer">
          <MoreVertical className="w-4 h-4" />
        </div>
      </div>
      <div className="space-y-2 text-xs text-gray-400">
        <div className="text-gray-400">Extracts key insights and compresses context.</div>
        <div className="mt-2 text-[10px] font-mono text-gray-500 bg-white/[0.02] p-1.5 rounded border border-white/[0.05]">
          mode: &gt;attentive
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 border-2 border-[#0f0f14]" style={{ backgroundColor: '#eab308' }} />
    </div>
  );
};

export default memo(SummaryNode);

```

**File: `src/components/flow/nodes/UniversalAgentNode.jsx`**
```text
import React from 'react';
import { Handle, Position } from 'reactflow';

const UniversalAgentNode = ({ data }) => {
  const { label, meta } = data;
  const role = meta?.role || 'AGENT';

  // Алгебраїчне визначення станів та стилів
  const roleStyles = {
    ORCHESTRATOR: 'border-blue-500 bg-blue-900/20 text-blue-300',
    EXECUTOR: 'border-emerald-500 bg-emerald-900/20 text-emerald-300',
    VALIDATOR: 'border-red-500 bg-red-900/20 text-red-300',
    SYNTHESIZER: 'border-purple-500 bg-purple-900/20 text-purple-300',
    DEFAULT: 'border-gray-500 bg-gray-900/20 text-gray-300'
  };

  const currentStyle = roleStyles[role] || roleStyles.DEFAULT;

  return (
    <div className={`px-4 py-3 rounded-lg border-2 backdrop-blur-md min-w-[220px] shadow-lg ${currentStyle}`}>
      <Handle type="target" position={Position.Top} className="w-2 h-2 !bg-gray-400 border-none" />

      <div className="flex flex-col">
        <span className="text-[10px] font-bold tracking-wider opacity-70">{role}</span>
        <span className="text-sm font-semibold mt-1 text-white">{label}</span>
      </div>

      <div className="mt-3 pt-2 border-t border-current/20 flex flex-col gap-1 text-xs opacity-90">
        <div className="flex justify-between">
          <span>Model:</span>
          <span className="font-mono">{meta?.model || 'N/A'}</span>
        </div>
        <div className="flex justify-between">
          <span>Tokens:</span>
          <span className="font-mono">{meta?.tokens_used || 0}</span>
        </div>
      </div>

      <Handle type="source" position={Position.Bottom} className="w-2 h-2 !bg-gray-400 border-none" />
    </div>
  );
};

export default UniversalAgentNode;
```

**File: `src/components/layout/Sidebar.jsx`**
```text
import React from 'react'
import { Activity, Terminal, Info, Brain, Database, AlertTriangle, ThumbsUp, ThumbsDown, MessageSquare, ChevronLeft, Plus, Home } from 'lucide-react'
import useStore from '../../store/useStore'

const Sidebar = () => {
  const { selectedNodeData, selectedEdgeData, createNewAnalysis, closeProject } = useStore()

  return (
    <div className="h-full flex flex-col glass-panel overflow-hidden">
      {/* Brand / Logo Area */}
      <div className="p-6 border-b border-white/[0.05] shrink-0 bg-black/20 relative">
        <button 
          onClick={closeProject}
          className="flex items-center text-gray-500 hover:text-white transition-colors mb-3 group text-[10px] font-bold uppercase tracking-widest"
        >
          <Home className="w-3 h-3 mr-2 transition-all" />
          Projects
        </button>
        <div className="flex items-center justify-between">
          <div className="text-white font-bold tracking-widest flex items-center">
            <span className="w-2 h-2 rounded-full bg-[#3b82f6] shadow-[0_0_10px_#3b82f6] mr-3 animate-pulse"></span>
            XAI INSPECTOR
          </div>
          <button 
            onClick={createNewAnalysis}
            className="p-1.5 rounded-lg bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-500 border border-emerald-500/20 transition-all shadow-[0_0_10px_rgba(16,185,129,0.1)]"
            title="New Analysis"
          >
            <Plus className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>

      {/* Main Content Area */}
      <div className="flex-1 overflow-y-auto p-4 custom-scrollbar">

        {/* ЯКЩО ВИБРАНА НОДА (АГЕНТ) */}
        {selectedNodeData ? (
          <div className="space-y-5 animate-in fade-in slide-in-from-left-4 duration-300">
            {/* Header */}
            <div>
              <div className="text-[10px] uppercase tracking-widest text-blue-400 mb-1 font-bold">
                {selectedNodeData.role} AGENT
              </div>
              <div className="text-xl font-bold text-white mb-2">{selectedNodeData.id}</div>
              <div className="flex space-x-2 text-[10px] font-mono">
                <span className="bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">
                  Model: {selectedNodeData.model}
                </span>
                <span className="bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">
                  Time: {selectedNodeData.execution_time}
                </span>
              </div>
            </div>

            {/* Reasoning */}
            <div>
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Brain className="w-3.5 h-3.5 mr-2 text-purple-400" /> Reasoning (Хід думок)
              </div>
              <div className="text-gray-300 bg-purple-500/10 p-3 rounded-lg border border-purple-500/20 text-sm leading-relaxed">
                {selectedNodeData.reasoning || 'No reasoning available.'}
              </div>
            </div>

            {/* Logs */}
            <div>
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Terminal className="w-3.5 h-3.5 mr-2 text-emerald-400" /> Execution Logs
              </div>
              <div className="text-gray-400 bg-black/60 p-3 rounded-lg border border-white/5 whitespace-pre-wrap leading-relaxed font-mono text-[11px]">
                {selectedNodeData.logs?.join('\n') || "No execution logs."}
              </div>
            </div>

            {/* HUMAN FEEDBACK SECTION */}
            <div className="pt-4 border-t border-white/10">
              <div className="text-[10px] text-gray-500 mb-3 uppercase tracking-widest font-bold flex items-center">
                <AlertTriangle className="w-3 h-3 mr-1.5" /> Оцінка експерта (Feedback)
              </div>

              <div className="space-y-2.5">
                <label className="flex items-center space-x-3 text-sm text-gray-300 cursor-pointer group">
                  <input type="checkbox" className="w-4 h-4 rounded border-white/20 bg-black text-emerald-500 focus:ring-0 focus:ring-offset-0" />
                  <span className="group-hover:text-white transition-colors">Логіка побудована правильно</span>
                </label>

                <label className="flex items-center space-x-3 text-sm text-gray-300 cursor-pointer group">
                  <input type="checkbox" className="w-4 h-4 rounded border-white/20 bg-black text-red-500 focus:ring-0 focus:ring-offset-0" />
                  <span className="text-red-400 group-hover:text-red-300 transition-colors">Галюцинація / Підробка фактів</span>
                </label>

                <label className="flex items-center space-x-3 text-sm text-gray-300 cursor-pointer group">
                  <input type="checkbox" className="w-4 h-4 rounded border-white/20 bg-black text-amber-500 focus:ring-0 focus:ring-offset-0" />
                  <span className="text-amber-400 group-hover:text-amber-300 transition-colors">Неефективне використання інструменту</span>
                </label>
              </div>

              <div className="flex space-x-2 mt-4">
                <button className="flex-1 py-2 bg-emerald-500/10 hover:bg-emerald-500/20 text-emerald-400 border border-emerald-500/20 rounded-lg text-xs font-bold flex items-center justify-center transition-all">
                  <ThumbsUp className="w-3.5 h-3.5 mr-1.5" /> Approve
                </button>
                <button className="flex-1 py-2 bg-red-500/10 hover:bg-red-500/20 text-red-400 border border-red-500/20 rounded-lg text-xs font-bold flex items-center justify-center transition-all">
                  <ThumbsDown className="w-3.5 h-3.5 mr-1.5" /> Reject
                </button>
              </div>

              <button className="w-full mt-2 py-2 bg-white/5 hover:bg-white/10 text-gray-300 border border-white/10 rounded-lg text-xs font-bold flex items-center justify-center transition-all">
                <MessageSquare className="w-3.5 h-3.5 mr-1.5" /> Додати коментар для LLM
              </button>
            </div>
          </div>
        )

        /* ЯКЩО ВИБРАНО РЕБРО (ШИНУ ДАНИХ) */
        : selectedEdgeData ? (
          <div className="space-y-5 animate-in fade-in slide-in-from-left-4 duration-300">
             <div>
              <div className="text-[10px] uppercase tracking-widest text-amber-400 mb-1 font-bold">
                DATA BUS INTERCEPT
              </div>
              <div className="text-lg font-bold text-white mb-2">Передача контексту</div>
              <div className="flex space-x-2 text-[10px] font-mono">
                <span className="bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">
                  Type: {selectedEdgeData.payload_type || 'Unknown'}
                </span>
                <span className="bg-white/5 border border-white/10 px-2 py-1 rounded text-gray-300">
                  Size: {selectedEdgeData.size || '0 B'}
                </span>
              </div>
            </div>

            <div>
              <div className="text-gray-400 mb-2 flex items-center text-xs uppercase tracking-wider font-bold">
                <Database className="w-3.5 h-3.5 mr-2 text-blue-400" /> Payload (Вміст)
              </div>
              <div className="text-gray-300 bg-[#0A0A0E] p-3 rounded-lg border border-white/10 font-mono text-xs leading-relaxed break-all">
                {selectedEdgeData.content || 'Empty payload'}
              </div>
            </div>
          </div>
        )

        /* ПУСТИЙ СТАН */
        : (
          <div className="flex flex-col items-center justify-center h-full text-center p-4 opacity-50">
            <div className="w-16 h-16 rounded-2xl border-2 border-dashed border-white/20 flex items-center justify-center mb-4">
              <Activity className="w-8 h-8 text-gray-400" />
            </div>
            <p className="text-gray-300 text-sm font-bold mb-1">Інспектор очікує</p>
            <p className="text-gray-500 text-xs">Клікніть на агента (ноду) або шину даних (лінію), щоб перевірити логіку AI.</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default Sidebar
```

**File: `src/components/layout/CopilotPanel.jsx`**
```text
import React, { useState, useRef, useEffect } from 'react'
import { Send, Copy, Check, PlayCircle } from 'lucide-react'
import useStore from '../../store/useStore'
import { clsx } from 'clsx'
import { marked } from 'marked'
import DOMPurify from 'dompurify'

// Змушуємо всі посилання в Markdown відкриватись у новій вкладці безпечно
DOMPurify.addHook('afterSanitizeAttributes', function (node) {
  if (node.tagName === 'A') {
    node.setAttribute('target', '_blank');
    node.setAttribute('rel', 'noopener noreferrer');
  }
});

const CopilotPanel = () => {
  const { messages, sendMessage, isThinking, syncYamlToGraph } = useStore()
  const [input, setInput] = useState('')
  const [copiedId, setCopiedId] = useState(null)

  // Використовуємо якір замість scrollTop
  const messagesEndRef = useRef(null)

  // Плавний скрол до якоря при зміні повідомлень
  useEffect(() => {
    if (messagesEndRef.current) {
      messagesEndRef.current.scrollIntoView({ behavior: 'smooth', block: 'end' })
    }
  }, [messages, isThinking])

  const handleSend = () => {
    if (!input.trim() || isThinking) return
    sendMessage(input)
    setInput('')
  }

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  const copyToClipboard = (text, id) => {
    navigator.clipboard.writeText(text)
    setCopiedId(id)
    setTimeout(() => setCopiedId(null), 2000)
  }

  const extractAndApplyYaml = (text) => {
    const match = text.match(/```yaml\s*([\s\S]*?)\s*```/)
    if (match && match[1]) {
      syncYamlToGraph(match[1])
    }
  }

  return (
    // ДОДАНО h-full ТУТ, щоб скрол працював всередині панелі
    <div className="h-full w-full flex flex-col z-20 shadow-[-10px_0_30px_rgba(0,0,0,0.5)] glass-panel">
      {/* Agent Header */}
      <div className="p-6 border-b border-white/[0.05] flex items-center space-x-4 bg-black/20 shrink-0">
        <div className="relative">
          <svg width="36" height="36" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" className="filter drop-shadow-[0_0_12px_#3b82f6]">
            <path d="M12 2L20.6603 7V17L12 22L3.33975 17V7L12 2Z" fill="#3b82f6" fillOpacity="0.1" stroke="#3b82f6" strokeWidth="1.5"/>
          </svg>
        </div>
        <div>
          <div className="text-white font-bold tracking-widest text-sm">NEXUS COPILOT</div>
          <div className="text-gray-400 text-[10px] flex items-center mt-1">
            <span className="w-1.5 h-1.5 rounded-full bg-green-500 mr-1.5"></span> Online
          </div>
        </div>
      </div>

      {/* Chat History */}
      <div className="flex-1 overflow-y-auto p-4 space-y-6">
        {messages?.map((msg, idx) => {
          const hasYaml = msg.role === 'model' && msg.text.includes('```yaml')
          return (
            <div key={idx} className={clsx("flex flex-col group", msg.role === 'user' ? "items-end" : "items-start")}>
              <div className={clsx("flex items-center space-x-2 text-[10px] text-gray-500 mb-1", msg.role === 'user' ? "flex-row-reverse space-x-reverse pr-1" : "pl-1")}>
                <span>{msg.role === 'user' ? 'YOU' : 'COPILOT'}</span>
                {msg.role === 'model' && (
                  <button
                    onClick={() => copyToClipboard(msg.text, idx)}
                    className="opacity-0 group-hover:opacity-100 transition-opacity p-1 hover:text-[#3b82f6]"
                  >
                    {copiedId === idx ? <Check className="w-3 h-3 text-green-500" /> : <Copy className="w-3 h-3" />}
                  </button>
                )}
              </div>
              <div className={clsx(
                "max-w-[95%] rounded-xl p-3.5 text-[13px] shadow-lg backdrop-blur-md border markdown-body",
                msg.role === 'user' ? "bg-white/[0.05] border-white/10 text-white rounded-tr-sm" : "bg-[#3b82f6]/10 border-[#3b82f6]/20 text-blue-50 rounded-tl-sm"
              )}>
                <div
                  dangerouslySetInnerHTML={{
                    // Дозволяємо атрибут target
                    __html: DOMPurify.sanitize(marked.parse(msg.text), { ADD_ATTR: ['target'] })
                  }}
                />

                {hasYaml && (
                  <button
                    onClick={() => extractAndApplyYaml(msg.text)}
                    className="mt-4 w-full flex items-center justify-center space-x-2 bg-[#3b82f6]/20 hover:bg-[#3b82f6]/40 border border-[#3b82f6]/30 py-2 px-3 rounded-lg text-[11px] font-bold text-[#3b82f6] transition-all group/btn"
                  >
                    <PlayCircle className="w-4 h-4 group-hover/btn:scale-110 transition-transform" />
                    <span>➡️ Застосувати Граф на Canvas</span>
                  </button>
                )}
              </div>
            </div>
          )
        })}
        {isThinking && (
          <div className="flex items-start">
            <div className="bg-[#3b82f6]/10 border border-[#3b82f6]/20 rounded-xl rounded-tl-sm p-3 flex space-x-1.5">
              <div className="w-1.5 h-1.5 bg-[#3b82f6] rounded-full animate-bounce"></div>
              <div className="w-1.5 h-1.5 bg-[#3b82f6] rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
              <div className="w-1.5 h-1.5 bg-[#3b82f6] rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
            </div>
          </div>
        )}
        {/* Невидимий якір для скролу */}
        <div ref={messagesEndRef} className="h-4 w-full shrink-0"></div>
      </div>

      {/* Chat Input */}
      <div className="p-4 bg-black/20 border-t border-white/[0.05] shrink-0">
        <div className="bg-[#0A0A0E] rounded-xl p-1 flex items-end border border-white/10 focus-within:border-[#3b82f6]/50 focus-within:shadow-[0_0_15px_rgba(59,130,246,0.15)] transition-all">
          <textarea
            rows={2}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Запитайте щось або попросіть згенерувати агентний граф..."
            className="bg-transparent border-none outline-none text-white text-[13px] flex-1 placeholder-gray-600 p-3 resize-none font-sans"
          ></textarea>
          <button
            onClick={handleSend}
            disabled={isThinking || !input.trim()}
            className="m-1.5 w-8 h-8 rounded-lg bg-white/[0.05] flex shrink-0 items-center justify-center hover:bg-[#3b82f6] hover:text-white transition-all disabled:opacity-50 text-gray-400"
          >
            <Send className="w-4 h-4" />
          </button>
        </div>
      </div>

      <style>{`
        .markdown-body h1, .markdown-body h2, .markdown-body h3 { font-weight: bold; margin-bottom: 0.5rem; color: #fff; }
        .markdown-body p { margin-bottom: 0.75rem; line-height: 1.6; }
        .markdown-body pre { background: rgba(0,0,0,0.3); padding: 0.75rem; border-radius: 0.5rem; border: 1px solid rgba(255,255,255,0.1); overflow-x: auto; margin-bottom: 0.75rem; }
        .markdown-body code { font-family: monospace; color: #60a5fa; }
        .markdown-body ul, .markdown-body ol { margin-left: 1.25rem; margin-bottom: 0.75rem; list-style-type: disc; }
        .markdown-body strong { color: #fff; font-weight: 800; }
        /* Стилі для посилань */
        .markdown-body a { color: #60a5fa; text-decoration: underline; cursor: pointer; pointer-events: auto; transition: color 0.2s; }
        .markdown-body a:hover { color: #93c5fd; text-decoration: underline; }
      `}</style>
    </div>
  )
}

export default CopilotPanel
```

**File: `src/components/layout/ConfigPanel.jsx`**
```text
import React, { useEffect, useState } from 'react';
import useStore from '../../store/useStore';
import { CopilotAPI } from '../../api/services';
import { Settings, Shield, Tool, MessageSquare } from 'lucide-react';

const ConfigPanel = () => {
  const { addNotification } = useStore();
  const [tools, setTools] = useState([]);
  const [config, setConfig] = useState({
    systemPrompt: "You are a helpful AI assistant.",
    enabledTools: [],
    guardrails: {
      blockInjections: true,
      requireApproval: false
    }
  });

  useEffect(() => {
    const fetchTools = async () => {
      try {
        const data = await CopilotAPI.getTools();
        setTools(data);
        setConfig(prev => ({ ...prev, enabledTools: data.map(t => t.name) }));
      } catch (e) {
        console.error("Failed to fetch tools", e);
      }
    };
    fetchTools();
  }, []);

  const handleToggleTool = (name) => {
    setConfig(prev => ({
      ...prev,
      enabledTools: prev.enabledTools.includes(name)
        ? prev.enabledTools.filter(t => t !== name)
        : [...prev.enabledTools, name]
    }));
  };

  const handleSave = () => {
    addNotification("Configuration saved locally (Demo mode)", "success");
    console.log("Saving config:", config);
  };

  return (
    <div className="flex flex-col h-full bg-[#0A0A0E] text-white p-6 overflow-y-auto border-l border-white/10">
      <div className="flex items-center gap-2 mb-8">
        <Settings className="w-5 h-5 text-blue-400" />
        <h2 className="text-xl font-bold">Agent Configuration</h2>
      </div>

      {/* System Prompt */}
      <div className="mb-8">
        <div className="flex items-center gap-2 mb-3 text-sm font-semibold text-gray-400">
          <MessageSquare className="w-4 h-4" />
          SYSTEM PROMPT
        </div>
        <textarea
          value={config.systemPrompt}
          onChange={(e) => setConfig({ ...config, systemPrompt: e.target.value })}
          className="w-full h-32 bg-white/[0.02] border border-white/10 rounded-lg p-3 text-sm focus:outline-none focus:border-blue-500/50 transition-colors resize-none"
          placeholder="Define the agent's behavior..."
        />
      </div>

      {/* Tools */}
      <div className="mb-8">
        <div className="flex items-center gap-2 mb-3 text-sm font-semibold text-gray-400">
          <Tool className="w-4 h-4" />
          AVAILABLE TOOLS
        </div>
        <div className="space-y-2">
          {tools.map(tool => (
            <div 
              key={tool.name}
              onClick={() => handleToggleTool(tool.name)}
              className={`flex items-center justify-between p-3 rounded-lg border transition-all cursor-pointer ${
                config.enabledTools.includes(tool.name) 
                  ? 'bg-blue-500/10 border-blue-500/30' 
                  : 'bg-white/[0.02] border-white/5 opacity-50'
              }`}
            >
              <div>
                <div className="text-sm font-medium">{tool.name}</div>
                <div className="text-xs text-gray-500 line-clamp-1">{tool.description}</div>
              </div>
              <div className={`w-2 h-2 rounded-full ${config.enabledTools.includes(tool.name) ? 'bg-blue-400' : 'bg-gray-600'}`} />
            </div>
          ))}
        </div>
      </div>

      {/* Guardrails */}
      <div className="mb-8">
        <div className="flex items-center gap-2 mb-3 text-sm font-semibold text-gray-400">
          <Shield className="w-4 h-4" />
          SAFETY GUARDRAILS
        </div>
        <div className="space-y-4">
          <label className="flex items-center justify-between cursor-pointer group">
            <span className="text-sm text-gray-300 group-hover:text-white transition-colors">
              Block Prompt Injections
            </span>
            <input 
              type="checkbox"
              checked={config.guardrails.blockInjections}
              onChange={() => setConfig({
                ...config,
                guardrails: { ...config.guardrails, blockInjections: !config.guardrails.blockInjections }
              })}
              className="w-4 h-4 rounded border-white/10 bg-white/5 text-blue-500 focus:ring-offset-0 focus:ring-0"
            />
          </label>
          <label className="flex items-center justify-between cursor-pointer group">
            <span className="text-sm text-gray-300 group-hover:text-white transition-colors">
              Human-in-the-loop Approval
            </span>
            <input 
              type="checkbox"
              checked={config.guardrails.requireApproval}
              onChange={() => setConfig({
                ...config,
                guardrails: { ...config.guardrails, requireApproval: !config.guardrails.requireApproval }
              })}
              className="w-4 h-4 rounded border-white/10 bg-white/5 text-blue-500 focus:ring-offset-0 focus:ring-0"
            />
          </label>
        </div>
      </div>

      <button
        onClick={handleSave}
        className="mt-auto w-full bg-blue-600 hover:bg-blue-500 text-white font-bold py-3 rounded-lg transition-all shadow-lg shadow-blue-900/20 active:scale-[0.98]"
      >
        Deploy Update
      </button>
    </div>
  );
};

export default ConfigPanel;

```

**File: `src/components/layout/ProjectDashboard.jsx`**
```text
import React from 'react';
import { Plus, Folder, Clock, ChevronRight } from 'lucide-react';
import useStore from '../../store/useStore';

const ProjectDashboard = () => {
  const { projects, createProject, selectProject } = useStore();

  const handleCreateProject = () => {
    const name = prompt('Enter project name:', `XAI Project #${(projects || []).length + 1}`);
    if (name) {
      createProject(name);
    }
  };

  return (
    <div className="min-h-screen w-full bg-[#0A0A0E] text-gray-300 p-12 overflow-y-auto">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="mb-12">
          <h1 className="text-4xl font-bold text-white mb-2 tracking-tight">NEXUS XAI IDE</h1>
          <p className="text-gray-500 font-mono text-sm tracking-widest uppercase">Select or create a workspace to begin trace analysis</p>
        </div>

        {/* Project Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {/* Create New Project Card */}
          <div 
            onClick={handleCreateProject}
            className="group cursor-pointer border border-dashed border-white/10 rounded-2xl p-8 flex flex-col items-center justify-center space-y-4 hover:border-emerald-500/50 hover:bg-emerald-500/[0.02] transition-all duration-300 min-h-[220px]"
          >
            <div className="w-12 h-12 rounded-full bg-white/[0.03] border border-white/10 flex items-center justify-center group-hover:scale-110 group-hover:bg-emerald-500/10 group-hover:border-emerald-500/50 transition-all duration-300">
              <Plus className="w-6 h-6 text-gray-400 group-hover:text-emerald-400" />
            </div>
            <div className="text-center">
              <div className="text-white font-semibold mb-1">Create New Project</div>
              <p className="text-gray-500 text-xs font-mono uppercase tracking-widest">Initialize fresh environment</p>
            </div>
          </div>

          {/* Existing Projects */}
          {projects?.map((project) => (
            <div 
              key={project.id}
              onClick={() => selectProject(project.id)}
              className="group cursor-pointer glass-panel border border-white/[0.05] rounded-2xl p-8 hover:border-blue-500/30 hover:bg-white/[0.04] transition-all duration-300 flex flex-col justify-between min-h-[220px]"
            >
              <div className="flex justify-between items-start mb-6">
                <div className="w-10 h-10 rounded-xl bg-blue-500/10 border border-blue-500/20 flex items-center justify-center">
                  <Folder className="w-5 h-5 text-blue-400" />
                </div>
                <ChevronRight className="w-5 h-5 text-gray-700 group-hover:text-blue-400 group-hover:translate-x-1 transition-all" />
              </div>
              
              <div>
                <h3 className="text-xl font-bold text-white mb-4 group-hover:text-blue-100 transition-colors">{project.name}</h3>
                
                <div className="flex items-center space-x-4 text-[10px] font-mono uppercase tracking-widest text-gray-500 border-t border-white/[0.05] pt-4">
                  <div className="flex items-center">
                    <Clock className="w-3 h-3 mr-1.5" />
                    {new Date(project.createdAt).toLocaleDateString()}
                  </div>
                  <div className="flex items-center">
                    <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 mr-1.5 shadow-[0_0_8px_#10b981]"></span>
                    Active
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Background Glow */}
      <div className="fixed top-0 right-0 w-[500px] h-[500px] bg-blue-500/5 rounded-full blur-[120px] pointer-events-none -z-10"></div>
      <div className="fixed bottom-0 left-0 w-[400px] h-[400px] bg-emerald-500/5 rounded-full blur-[100px] pointer-events-none -z-10"></div>
    </div>
  );
};

export default ProjectDashboard;

```

**File: `src/store/useStore.js`**
```javascript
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
```
