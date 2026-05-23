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
