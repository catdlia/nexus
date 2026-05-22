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
        # Listen to the new NEXUS tasks topic
        consumer.subscribe(['nexus_tasks'])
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

    print("🚀 NEXUS Worker Node успішно запущено!")
    print(f"📡 Очікування завдань у топіку 'nexus_tasks'...")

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
            msg = await asyncio.to_thread(consumer.poll, 1.0)
            
            if msg is None:
                continue
            if msg.error():
                print(f"⚠️ Kafka error: {msg.error()}")
                continue

            # Обробка вхідного завдання
            try:
                task_payload = json.loads(msg.value().decode('utf-8'))
                task_id = task_payload.get("task_id")
                job_id = task_payload.get("job_id")
                prompt = task_payload.get("prompt")

                if not task_id or not prompt:
                    print("⚠️ Отримано невалідний формат завдання")
                    continue

                print(f"📥 Нове завдання [{task_id}]: {prompt}")

                # Виконання логіки агента (ReAct цикл)
                final_answer = await engine.run(task_id, prompt)
                
                # Повернення результату в Kafka для Оркестратора
                result_payload = {
                    "task_id": task_id,
                    "job_id": job_id,
                    "result": final_answer
                }
                producer.produce('nexus_results', key=task_id, value=json.dumps(result_payload))
                producer.flush()
                
                # Збереження результату у векторну базу даних
                memory.save_text(
                    text=final_answer, 
                    metadata={"task_id": task_id, "job_id": job_id, "prompt": prompt, "type": "final_result"}
                )
                
                print(f"✅ Завдання {task_id} виконано. Результат відправлено в 'nexus_results'.")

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
