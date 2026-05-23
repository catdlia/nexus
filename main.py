import asyncio
import json
import os
import signal
from dotenv import load_dotenv
from confluent_kafka import Consumer, Producer
from vector_db.memory import QdrantMemory
from vector_db.tool_registry import ToolRegistry
from tools.web_search import WebSearchTool
from tools.file_system import FileSystemTool
from tools.python_executor import PythonExecutorTool
from tools.http_request import HttpTool
from engine.react_loop import AgentEngine
from engine.graph_compiler import GraphCompiler

load_dotenv()

async def main():
    kafka_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    
    conf_consumer = {
        'bootstrap.servers': kafka_servers,
        'group.id': 'nexus-core-group',
        'auto.offset.reset': 'earliest'
    }
    
    producer = Producer({'bootstrap.servers': kafka_servers})
    consumer = Consumer(conf_consumer)
    consumer.subscribe(['graph-generation-requests', 'node-execution-requests'])

    qdrant_host = os.getenv("QDRANT_HOST", "localhost")
    qdrant_port = int(os.getenv("QDRANT_PORT", 6333))
    
    memory = QdrantMemory(host=qdrant_host, port=qdrant_port)
    
    # 1. Ініціалізуємо всі доступні інструменти
    tools_dict = {
        "web_search": WebSearchTool(),
        "file_system": FileSystemTool(),
        "python_executor": PythonExecutorTool(),
        "http_request": HttpTool()
    }
    
    tool_registry = ToolRegistry(host=qdrant_host, port=qdrant_port)
    # Реєструємо інструменти в Qdrant
    for tool_name, tool_instance in tools_dict.items():
        tool_registry.register_tool(tool_instance)

    api_key = os.getenv("GROQ_API_KEY")
    compiler = GraphCompiler(api_key=api_key, tool_registry=tool_registry)
    
    # 2. Передаємо словник реальних інструментів у рушій
    engine = AgentEngine(
        api_key=api_key, 
        kafka_producer=producer, 
        memory=memory, 
        available_tools=tools_dict
    )

    print("🚀 NEXUS Core Worker запущено! (Real Tool Execution Enabled)")

    run = True
    def stop(s, f): nonlocal run; run = False
    signal.signal(signal.SIGINT, stop)

    try:
        while run:
            msg = await asyncio.to_thread(consumer.poll, 1.0)
            if msg is None or msg.error(): continue

            topic = msg.topic()
            data = json.loads(msg.value().decode('utf-8'))
            task_id = data.get("task_id", "unknown")

            if topic == 'graph-generation-requests':
                graph = await compiler.compile_graph(data.get("prompt"))
                producer.produce('graph-generated', key=task_id, value=json.dumps({"task_id": task_id, "yaml": graph}))
                producer.flush()

            elif topic == 'node-execution-requests':
                node_type = data.get("node_type", "MAIN")
                requested_tool_names = data.get("tools", []) # Наприклад: ["web_search", "http_request"]
                
                # 3. Витягуємо JSON-схеми запрошених інструментів з реєстру
                schemas_list = []
                for t_name in requested_tool_names:
                    schema = tool_registry.get_tool_schema(t_name)
                    if schema:
                        schemas_list.append(schema)
                    else:
                        print(f"⚠️ Попередження: Схему для інструмента '{t_name}' не знайдено в реєстрі.")

                await engine.run(
                    task_id=task_id,
                    prompt=data.get("prompt"),
                    node_type=node_type,
                    tools=schemas_list # Передаємо готові схеми для LLM
                )
    finally:
        consumer.close()

if __name__ == "__main__":
    asyncio.run(main())
