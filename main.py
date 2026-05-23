import asyncio
import json
import os
import signal
import yaml
from dotenv import load_dotenv
from confluent_kafka import Consumer, Producer

# Імпорт компонентів Vector DB
from vector_db.memory import QdrantMemory
from vector_db.tool_registry import ToolRegistry

# Імпорт базових інструментів
from tools.web_search import WebSearchTool
from tools.file_system import FileSystemTool
from tools.python_executor import PythonExecutorTool
from tools.http_request import HttpTool

# Імпорт AI Engine компонентів
from engine.react_loop import AgentEngine
from engine.graph_compiler import GraphCompiler
from engine.copilot import CopilotEngine
from engine.dag_orchestrator import DagOrchestrator
from engine.tool_generator import ToolGenerator
from engine.consensus import ConsensusEngine

load_dotenv()

async def main():
    # 1. Налаштування Kafka
    kafka_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    
    conf_consumer = {
        'bootstrap.servers': kafka_servers,
        'group.id': 'nexus-unified-worker-group',
        'auto.offset.reset': 'earliest'
    }
    
    producer = Producer({'bootstrap.servers': kafka_servers})
    consumer = Consumer(conf_consumer)
    
    # Підписка на всі ключові топіки (Quad Consumer Mode)
    topics = [
        'graph-generation-requests', 
        'node-execution-requests', 
        'workflow-execute-requests', 
        'copilot-requests'
    ]
    consumer.subscribe(topics)

    # 2. Ініціалізація інфраструктури та пам'яті
    qdrant_host = os.getenv("QDRANT_HOST", "localhost")
    qdrant_port = int(os.getenv("QDRANT_PORT", 6333))
    
    memory = QdrantMemory(host=qdrant_host, port=qdrant_port)
    tool_registry = ToolRegistry(host=qdrant_host, port=qdrant_port)
    
    # 3. Реєстрація стартового набору інструментів
    tools_dict = {
        "web_search": WebSearchTool(),
        "file_system": FileSystemTool(),
        "python_executor": PythonExecutorTool(),
        "http_request": HttpTool()
    }
    for t_instance in tools_dict.values():
        tool_registry.register_tool(t_instance)

    # 4. Ініціалізація AI Engines
    api_key = os.getenv("GROQ_API_KEY")
    
    compiler = GraphCompiler(api_key=api_key, tool_registry=tool_registry)
    engine = AgentEngine(api_key=api_key, kafka_producer=producer, memory=memory, available_tools=tools_dict)
    copilot = CopilotEngine(api_key=api_key)
    dag_orchestrator = DagOrchestrator(agent_engine=engine, tool_registry=tool_registry)
    tool_generator = ToolGenerator(api_key=api_key, tool_registry=tool_registry)

    print(f"🚀 NEXUS Unified Worker запущено!")
    print(f"📡 Слухаю топіки: {', '.join(topics)}")

    run = True
    def stop(s, f): nonlocal run; run = False
    signal.signal(signal.SIGINT, stop)
    signal.signal(signal.SIGTERM, stop)

    try:
        while run:
            # Використовуємо асинхронний poll, щоб не блокувати event loop
            msg = await asyncio.to_thread(consumer.poll, 1.0)
            
            if msg is None: continue
            if msg.error():
                print(f"⚠️ Kafka error: {msg.error()}")
                continue

            topic = msg.topic()
            try:
                payload = json.loads(msg.value().decode('utf-8'))
            except json.JSONDecodeError:
                print(f"❌ Помилка декодування JSON у топіку {topic}")
                continue
                
            task_id = payload.get("task_id", "unknown")

            # --- ГІЛКА 1: Генерація Графа (Зоопарк моделей) ---
            if topic == 'graph-generation-requests':
                prompt = payload.get("prompt")
                print(f"🏗️ Створення пайплайну для задачі: {task_id}")
                yaml_graph = await compiler.compile_graph(prompt)
                
                producer.produce(
                    'graph-generated', 
                    key=task_id, 
                    value=json.dumps({"task_id": task_id, "yaml": yaml_graph}).encode('utf-8')
                )
                producer.flush()

            # --- ГІЛКА 2: Ручне виконання ноди ---
            elif topic == 'node-execution-requests':
                prompt = payload.get("prompt")
                node_type = payload.get("node_type", "MAIN")
                requested_tools = payload.get("tools", [])
                
                # Витягуємо схеми інструментів для LLM
                schemas = [tool_registry.get_tool_schema(t) for t in requested_tools if tool_registry.get_tool_schema(t)]
                
                print(f"⚙️ Виконання ноди {node_type} [{task_id}]")
                await engine.run(task_id=task_id, prompt=prompt, node_type=node_type, tools=schemas)

            # --- ГІЛКА 3: Повне виконання DAG пайплайну ---
            elif topic == 'workflow-execute-requests':
                yaml_content = payload.get("yaml_content")
                if yaml_content:
                    print(f"⚡ Запуск оркестрації графа: {task_id}")
                    await dag_orchestrator.execute_workflow(task_id, yaml_content)
                else:
                    print(f"❌ Помилка: відсутній yaml_content для задачі {task_id}")

            # --- ГІЛКА 4: Copilot Чат в IDE ---
            elif topic == 'copilot-requests':
                print(f"💬 Copilot запит для сесії: {task_id}")
                response = await copilot.chat(
                    message=payload.get("message", ""),
                    active_file=payload.get("context_file", ""),
                    file_content=payload.get("context_content", ""),
                    history=payload.get("history", [])
                )
                
                producer.produce(
                    'copilot-responses', 
                    key=task_id, 
                    value=json.dumps({"task_id": task_id, "response": response}).encode('utf-8')
                )
                producer.flush()

    except Exception as e:
        print(f"❌ Критична помилка у воркері: {e}")
    finally:
        consumer.close()
        print("👋 Воркер зупинено.")

if __name__ == "__main__":
    asyncio.run(main())
sumer.close()
        print("👋 Воркер зупинено.")

if __name__ == "__main__":
    asyncio.run(main())
