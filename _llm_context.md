# Context for LLM

### Project Structure:
```text
./
    README.md
    SYSTEM.md
    docker-compose.yml
    main.py
    tools/
        base_tool.py
        web_search.py
    vector_db/
        memory.py
    engine/
        react_loop.py
```

### File Contents:

**File: `README.md`**
```markdown
# ai-test

AI CI/CD Pipeline
```

**File: `SYSTEM.md`**
```markdown
# AI CI/CD Pipeline — System Architecture

## Overview

This is a self-hosted AI-powered CI/CD pipeline running on a hybrid Kubernetes cluster. It automatically reviews pull requests using multiple LLM models, blocks merges on critical vulnerabilities, builds Docker images, and deploys applications — all triggered by git events.

---

## Infrastructure

### Nodes

| Node | Role | Arch | Location |
|------|------|------|----------|
| `cicd-master` | K3s Master + Control Plane | amd64 | DigitalOcean Droplet (165.232.70.148) |
| `armbian` | K3s Worker (Edge) | arm64 | X96 Mini TV Box (home network) |

Nodes are connected via **Tailscale VPN**:
- Master Tailscale IP: `100.87.178.35`
- Worker Tailscale IP: `100.83.209.28`

K3s uses `--flannel-iface=tailscale0` so all pod traffic routes through the encrypted VPN tunnel.

---

## Services

### Forgejo (VCS)
- **URL**: `http://forgejo.100.87.178.35.nip.io`
- **Namespace**: `forgejo`
- **Internal**: `http://forgejo-http.forgejo.svc.cluster.local:3000`
- Self-hosted Git server (GitHub alternative)
- Protected branches: `main` and `dev` require 1 approval, no direct push
- Sends webhook events to `webhook-svc` on every PR and push

### Kafka (Message Bus)
- **Namespace**: `kafka`
- **Internal**: `kafka.kafka.svc.cluster.local:9092`
- **Mode**: KRaft (no ZooKeeper), PLAINTEXT, single node
- **Topics**:
  - `ai-review` — triggered on PR open/update
  - `docker-build` — triggered on push to `main` or `dev`

### Webhook Service (`webhook-svc`)
- **Type**: FastAPI + uvicorn
- **Internal**: `http://webhook-svc.default.svc.cluster.local:8000`
- **Node**: amd64 (master)
- Receives Forgejo webhook HTTP POST requests
- Parses event type and branch, produces structured messages to Kafka
- Logic:
  - PR to `dev` → `ai-review` topic with `pr_type: feature_to_dev`, `emoji: 🟦`
  - PR to `main` → `ai-review` topic with `pr_type: dev_to_main`, `emoji: 🟨`
  - Push to `dev` or `main` → `docker-build` topic

### AI Agent (`ai-agent`)
- **Type**: Python asyncio service (runs as systemd on master host, not in K8s)
- **Systemd unit**: `/etc/systemd/system/ai-agent.service`
- **Venv**: `/root/cicd-project/venv`
- **Kafka group**: `ai-agent-final-group`
- Consumes `ai-review` topic
- For each PR:
  1. Fetches `.diff` from Forgejo API
  2. Clones full repo into `/tmp/repo-{pr_number}/`, checks out PR branch
  3. Sends diff to **4 Groq models** in parallel (async)
  4. Sends diff + full codebase to **Gemini CLI** via subprocess (sync, in executor)
  5. Aggregates results, checks for critical keywords
  6. Posts formatted Markdown comment to PR via Forgejo API
  7. Posts `REQUEST_CHANGES` or `APPROVED` review via Forgejo API

#### Groq Models (Micro-Review — diff only)
```
meta-llama/llama-4-scout-17b-16e-instruct
llama-3.3-70b-versatile
openai/gpt-oss-120b
qwen/qwen3-32b
```

#### Gemini CLI (Macro-Review — full codebase + diff)
- Runs as: `cat prompt.txt | gemini -p "..." --skip-trust`
- Authenticated via Google account session on host
- Sees entire repository for architectural analysis

#### Critical Vulnerability Detection
Keywords that trigger blocking:
```python
["sql injection", "remote code execution", "rce", "eval(",
 "критична вразливість", "критична помилка", "небезпечна"]
```
If detected → PR gets `REQUEST_CHANGES` review → merge blocked by branch protection.

### Deployer (`ai-deployer`)
- **Type**: Python service in K8s Deployment
- **Namespace**: `default`
- **Node**: amd64 (master)
- **Kafka group**: `deployer-group`
- Consumes `docker-build` topic
- For each push to `main`/`dev`:
  1. Clones repo
  2. Checks for `Dockerfile` (skips if missing)
  3. Runs `docker build` via mounted `/var/run/docker.sock`
  4. Imports image into K3s containerd via `k3s ctr images import`
  5. Runs `kubectl set image deployment/{app_name}` or creates new Deployment
- Uses kubeconfig mounted as ConfigMap with Tailscale IP (`100.87.178.35:6443`)

### Telegram Bot (`tg-bot`)
- **Type**: aiogram 3 + KafkaConsumer
- **Node**: arm64 (X96 worker) — runs on edge device at home
- **Kafka group**: `tg-bot-final-group`
- Consumes both `ai-review` and `docker-build` topics
- Sends notifications to Telegram group:
  - 🟦 New PR feature → dev
  - 🟨 New PR dev → main
  - 🟩 Merge to main (deploy triggered)
  - 🟨 Merge to dev

---

## Event Flow

```
Developer pushes feature branch
        │
        ▼
Forgejo detects push → developer opens PR (feature → dev)
        │
        ▼
Forgejo sends webhook POST to webhook-svc:8000/webhook
        │
        ▼
webhook-svc produces message to Kafka topic: ai-review
        │
        ├──────────────────────────────────┐
        ▼                                  ▼
ai-agent consumes                    tg-bot consumes
        │                                  │
        ▼                                  ▼
Fetches diff + clones repo         Sends 🟦 to Telegram
        │
        ├─────────────────────┐
        ▼                     ▼
Groq API (4 models)    Gemini CLI (full context)
        │                     │
        └──────────┬──────────┘
                   ▼
        Aggregated review comment
        posted to PR in Forgejo
                   │
                   ▼
        Critical? → REQUEST_CHANGES (merge blocked)
        Clean?   → APPROVED

─────────── After PR is approved and merged ───────────

Forgejo push event → webhook-svc → docker-build topic
        │
        ├──────────────────────────────────┐
        ▼                                  ▼
ai-deployer consumes               tg-bot sends 🟩
        │
        ▼
git clone → docker build → k3s import → kubectl set image
```

---

## Branch Strategy

```
main     ← production (auto-deploy on merge)
  ↑         requires 1 approval, no direct push
dev      ← integration branch
  ↑         requires 1 approval, no direct push
feature/* ← developer working branches (free push)
```

---

## API Endpoints Used

### Forgejo REST API (`/api/v1/`)
| Method | Path | Purpose |
|--------|------|---------|
| GET | `/repos/{owner}/{repo}/pulls/{index}.diff` | Fetch PR diff |
| GET | `/repos/{owner}/{repo}/pulls/{index}` | Get PR metadata + HEAD sha |
| POST | `/repos/{owner}/{repo}/issues/{index}/comments` | Post review comment |
| POST | `/repos/{owner}/{repo}/pulls/{index}/reviews` | Post approval/block |
| POST | `/repos/{owner}/{repo}/branches` | Create branch |
| POST | `/repos/{owner}/{repo}/branch_protections` | Set branch protection |
| PATCH | `/repos/{owner}/{repo}/branch_protections/{name}` | Update protection |

---

## Environment Variables

### ai-agent (systemd)
```
KAFKA_BROKER=10.43.33.220:9092
FORGEJO_URL=http://10.43.42.42:3000
FORGEJO_TOKEN=aecf2e83a87a84b43598a3efd7dda1469133813a
GROQ_API_KEY=gsk_...
```

### ai-deployer (K8s)
```
KAFKA_BROKER=kafka.kafka.svc.cluster.local:9092
KUBECONFIG=/root/.kube/config  (mounted ConfigMap)
```

### tg-bot (K8s, arm64 node)
```
KAFKA_BROKER=kafka.kafka.svc.cluster.local:9092
BOT_TOKEN=hardcoded in bot.py (known issue — move to secret)
CHAT_ID=hardcoded in bot.py (known issue — move to secret)
```

---

## Known Issues / Tech Debt

- `BOT_TOKEN` and `CHAT_ID` are hardcoded in `bot.py` — should be Kubernetes Secrets
- Gemini CLI daily quota limits on free tier — authenticated via Google account session
- `ai-agent` runs as systemd (not K8s) because Gemini CLI requires host session auth
- Kafka single-node (no replication) — not production-grade
- Bitnami Kafka image availability issues — using custom single-node manifest
- `/etc/hosts` manually patched on master for Kubernetes DNS resolution from host

---

## File Structure

```
/root/cicd-project/
├── webhook/
│   ├── webhook.py        # FastAPI webhook receiver
│   ├── Dockerfile
│   └── requirements.txt
├── agent/
│   ├── agent.py          # AI review agent (systemd)
│   └── agent-deploy.yaml # (legacy K8s manifest)
├── deployer/
│   ├── deployer.py       # Docker build + K8s deploy
│   ├── Dockerfile
│   ├── deployer-deploy.yaml
│   └── kubeconfig        # K3s config with Tailscale IP
└── venv/                 # Python venv for agent

/root/tgbot/              # on armbian (X96)
├── bot.py
└── Dockerfile
```

---

## Cluster State Commands

```bash
# All pods
kubectl get pods -A

# Logs
kubectl logs -f deployment/webhook-deploy
kubectl logs -f deployment/ai-deployer
kubectl logs -f deployment/tg-bot
journalctl -u ai-agent -f

# Kafka consumer groups lag
kubectl exec -it -n kafka deployment/kafka -- \
  /opt/bitnami/kafka/bin/kafka-consumer-groups.sh \
  --bootstrap-server localhost:9092 --list

# Services
kubectl get svc -A
```

```

**File: `docker-compose.yml`**
```yaml
services:
  qdrant:
    image: qdrant/qdrant:v1.9.0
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

  agent-worker:
    build: .
    container_name: agent-worker
    depends_on:
      kafka:
        condition: service_healthy
      qdrant:
        condition: service_started
    environment:
      - KAFKA_BOOTSTRAP_SERVERS=kafka:9092
      - QDRANT_HOST=qdrant
      - QDRANT_PORT=6333
      - GROQ_API_KEY=${GROQ_API_KEY}
    volumes:
      - .:/app

volumes:
  qdrant_storage:

```

**File: `main.py`**
```python
import asyncio
import json
import os
import signal
from dotenv import load_dotenv
from confluent_kafka import Consumer, Producer
from vector_db.memory import QdrantMemory
from tools.web_search import WebSearchTool
from engine.react_loop import AgentEngine

# Завантаження змінних оточення
load_dotenv()

async def main():
    # Налаштування Kafka
    kafka_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    
    conf_consumer = {
        'bootstrap.servers': kafka_servers,
        'group.id': 'worker-node-group',
        'auto.offset.reset': 'earliest'
    }
    
    conf_producer = {
        'bootstrap.servers': kafka_servers
    }

    try:
        consumer = Consumer(conf_consumer)
        producer = Producer(conf_producer)
        consumer.subscribe(['agent-tasks'])
    except Exception as e:
        print(f"❌ Помилка підключення до Kafka: {e}")
        return

    # Ініціалізація компонентів
    qdrant_host = os.getenv("QDRANT_HOST", "localhost")
    qdrant_port = int(os.getenv("QDRANT_PORT", 6333))
    
    memory = QdrantMemory(host=qdrant_host, port=qdrant_port)
    tools = [WebSearchTool()]
    
    groq_api_key = os.getenv("GROQ_API_KEY")
    if not groq_api_key:
        print("❌ Помилка: GROQ_API_KEY не знайдено в .env")
        return

    engine = AgentEngine(
        api_key=groq_api_key,
        tools=tools,
        kafka_producer=producer
    )

    print("🚀 Worker Node успішно запущено!")
    print(f"📡 Очікування завдань у топіку 'agent-tasks'...")

    run = True
    def stop_node(sig, frame):
        nonlocal run
        print("\n🛑 Зупинка Worker Node...")
        run = False

    signal.signal(signal.SIGINT, stop_node)
    signal.signal(signal.SIGTERM, stop_node)

    try:
        while run:
            # Опитування Kafka на наявність нових повідомлень
            msg = consumer.poll(1.0)
            
            if msg is None:
                continue
            if msg.error():
                print(f"⚠️ Kafka error: {msg.error()}")
                continue

            # Обробка вхідного завдання
            try:
                task_payload = json.loads(msg.value().decode('utf-8'))
                task_id = task_payload.get("task_id")
                prompt = task_payload.get("prompt")

                if not task_id or not prompt:
                    print("⚠️ Отримано невалідний формат завдання (missing task_id or prompt)")
                    continue

                print(f"📥 Нове завдання [{task_id}]: {prompt}")

                # Виконання логіки агента
                final_answer = await engine.run(task_id, prompt)
                
                # Збереження результату у векторну базу даних
                memory.save_text(
                    text=final_answer, 
                    metadata={"task_id": task_id, "prompt": prompt, "type": "final_result"}
                )
                
                print(f"✅ Завдання {task_id} виконано. Результат збережено в Qdrant.")

            except json.JSONDecodeError:
                print("❌ Помилка: Неможливо розпарсити JSON завдання")
            except Exception as e:
                print(f"❌ Критична помилка при обробці завдання: {e}")

    finally:
        # Закриття з'єднань
        consumer.close()
        print("👋 Worker Node завершив роботу.")

if __name__ == "__main__":
    asyncio.run(main())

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

**File: `tools/web_search.py`**
```python
from tools.base_tool import BaseTool
from typing import Any

class WebSearchTool(BaseTool):
    """
    Інструмент для пошуку інформації в інтернеті (заглушка для хакатону).
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Пошуковий запит"
                }
            },
            "required": ["query"]
        }
        super().__init__(
            name="web_search",
            description="Шукає актуальну інформацію в інтернеті за запитом.",
            parameters_schema=schema
        )

    async def execute(self, query: str) -> str:
        # Для хакатону повертаємо мок-дані
        return f"Результати пошуку для '{query}': AI-агенти на базі Groq стають дедалі популярнішими завдяки високій швидкості генерації."

```

**File: `vector_db/memory.py`**
```python
from qdrant_client import QdrantClient
from qdrant_client.http import models
import os
import uuid

class QdrantMemory:
    """
    Клас для роботи з векторною базою даних Qdrant.
    """
    def __init__(self, host: str = "localhost", port: int = 6333):
        self.client = QdrantClient(host=host, port=port)
        self.collection_name = "agent_memory"
        self._ensure_collection()

    def _ensure_collection(self):
        """
        Перевіряє наявність колекції і створює її, якщо вона відсутня.
        """
        try:
            if not self.client.collection_exists(self.collection_name):
                # Для хакатону використовуємо розмір вектора 384 (стандарт для багатьох моделей)
                # У реальному проекті тут має бути ініціалізація моделі ембеддінгів
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
                )
                print(f"Колекція {self.collection_name} створена.")
        except Exception as e:
            print(f"Помилка при перевірці/створенні колекції: {e}")

    def save_text(self, text: str, metadata: dict = None):
        """
        Зберігає текст у векторну базу.
        """
        try:
            # Для хакатону генеруємо випадковий вектор (заглушка)
            # У продуктиві тут має бути embedding_model.encode(text)
            import numpy as np
            vector = np.random.rand(384).tolist()
            
            self.client.upsert(
                collection_name=self.collection_name,
                points=[
                    models.PointStruct(
                        id=str(uuid.uuid4()),
                        vector=vector,
                        payload={"text": text, **(metadata or {})}
                    )
                ]
            )
        except Exception as e:
            print(f"Помилка при збереженні тексту в Qdrant: {e}")

    def search(self, query: str, limit: int = 3):
        """
        Пошук схожих записів.
        """
        try:
            # Заглушка для пошуку (використовуємо випадковий вектор)
            import numpy as np
            vector = np.random.rand(384).tolist()
            
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=vector,
                limit=limit
            )
            return [res.payload.get("text") for res in results]
        except Exception as e:
            print(f"Помилка при пошуку в Qdrant: {e}")
            return []

```

**File: `engine/react_loop.py`**
```python
import json
import time
from typing import List, Dict, Any
from groq import Groq
from tools.base_tool import BaseTool
from confluent_kafka import Producer

class AgentEngine:
    """
    Головний рушій агента, що реалізує ReAct-цикл з використанням Groq API.
    """
    def __init__(self, api_key: str, tools: List[BaseTool], kafka_producer: Producer):
        self.client = Groq(api_key=api_key)
        self.tools = {t.name: t for t in tools}
        self.openai_tools = [t.to_openai_tool() for t in tools]
        self.producer = kafka_producer
        self.topic_logs = "agent-steps" # Топік для кроків виконання
        self.model = "llama-3.3-70b-versatile"

    def _send_to_kafka(self, task_id: str, step_type: str, content: Any, status: str = "processing"):
        """
        Відправляє подію у Kafka у визначеному форматі.
        """
        payload = {
            "task_id": task_id,
            "status": status,
            "step_type": step_type,
            "content": content,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
        try:
            self.producer.produce(
                self.topic_logs, 
                key=task_id, 
                value=json.dumps(payload).encode('utf-8')
            )
            self.producer.flush()
        except Exception as e:
            print(f"Помилка відправки в Kafka: {e}")

    async def run(self, task_id: str, prompt: str, max_steps: int = 10):
        """
        Запускає ReAct-цикл для виконання завдання.
        """
        # Оптимізований системний промпт для Llama 3 на Groq
        messages = [
            {
                "role": "system", 
                "content": "You are a helpful assistant with access to tools. Help the user with their request. ALWAYS answer in Ukrainian language."
            },
            {"role": "user", "content": prompt}
        ]
        
        step = 0
        while step < max_steps:
            step += 1
            
            try:
                self._send_to_kafka(task_id, "thought", f"Аналізую крок {step}...")

                # Запит до Groq
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    tools=self.openai_tools,
                    tool_choice="auto",
                    temperature=0.1 # Зменшуємо температуру для стабільності інструментів
                )
                
                response_message = response.choices[0].message
                tool_calls = response_message.tool_calls

                # Додаємо відповідь асистента в історію (важливо для Groq)
                messages.append(response_message)

                if tool_calls:
                    for tool_call in tool_calls:
                        function_name = tool_call.function.name
                        function_args = json.loads(tool_call.function.arguments)
                        
                        self._send_to_kafka(task_id, "action", {
                            "tool": function_name,
                            "arguments": function_args
                        })
                        
                        tool = self.tools.get(function_name)
                        observation = await tool.execute(**function_args) if tool else f"Error: Tool {function_name} not found."
                        
                        self._send_to_kafka(task_id, "observation", observation)
                        
                        # Додаємо результат інструменту
                        messages.append({
                            "tool_call_id": tool_call.id,
                            "role": "tool",
                            "name": function_name,
                            "content": str(observation),
                        })
                else:
                    final_content = response_message.content
                    if final_content:
                        self._send_to_kafka(task_id, "final_answer", final_content, status="completed")
                        return final_content
                    else:
                        # Якщо модель повернула пусту відповідь без інструментів
                        continue

            except Exception as e:
                error_msg = f"Помилка в ReAct-циклі: {str(e)}"
                self._send_to_kafka(task_id, "error", error_msg, status="failed")
                return error_msg
        
        timeout_msg = "Досягнуто ліміт кроків виконання."
        self._send_to_kafka(task_id, "final_answer", timeout_msg, status="timeout")
        return timeout_msg

```
