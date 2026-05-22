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
