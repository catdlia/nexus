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
        'auto.offset.reset': 'earliest'
    }
    
    producer = Producer({'bootstrap.servers': kafka_servers})
    consumer = Consumer(conf_consumer)
    consumer.subscribe(['copilot-requests'])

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
    copilot = CopilotEngine(api_key=api_key, tool_generator=tool_generator)
    orchestrator = DagOrchestrator(agent_engine=engine, tool_generator=tool_generator, tool_registry=tool_registry)

    print("🚀 NEXUS Autonomous Worker із Менеджером Фаз запущено!")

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

            if topic == 'copilot-requests':
                try:
                    response = await copilot.chat(
                        message=payload.get("message", ""),
                        active_file=payload.get("context_file", ""),
                        file_content=payload.get("context_content", ""),
                        history=payload.get("history", [])
                    )

                    # Extract Task/Intent
                    if response.startswith("ACTION_TRIGGER_EXECUTION:"):
                        task_desc = response.replace("ACTION_TRIGGER_EXECUTION:", "").strip()
                        
                        confirm_text = (
                            f"🚀 План затверджено! Починаю Побудову (ALPHA).\n\n"
                            f"**Спостерігайте за 'Дзеркалом Свідомості' на графі.**\n"
                            f"Widget API: `http://localhost:8000/api/v1/widget/{task_id}`"
                        )
                        producer.produce('copilot-responses', key=task_id, value=json.dumps({"task_id": task_id, "response": confirm_text}))
                        
                        # Запуск Alpha-фази через Оркестратор
                        asyncio.create_task(orchestrator.run_alpha_phase({"task_summary": task_desc}, task_id))
                    
                    elif "Requirements Artifact" in response:
                        # User feedback on requirement gathering
                        producer.produce('copilot-responses', key=task_id, value=json.dumps({"task_id": task_id, "response": response}))
                    
                    else:
                        producer.produce('copilot-responses', key=task_id, value=json.dumps({"task_id": task_id, "response": response}))
                    
                    producer.flush()
                except Exception as e:
                    error_msg = f"❌ Помилка воркера: {str(e)}"
                    producer.produce('copilot-responses', key=task_id, value=json.dumps({"task_id": task_id, "response": error_msg}))
                    producer.flush()

        except Exception as e:
            print(f"❌ Критична помилка: {e}")
            await asyncio.sleep(1)

    consumer.close()
    print("👋 Воркер завершив роботу.")

if __name__ == "__main__":
    asyncio.run(main())
