import json
import time
import asyncio
from typing import List, Dict, Any
from groq import AsyncGroq
from tools.base_tool import BaseTool
from confluent_kafka import Producer
from vector_db.memory import QdrantMemory
from engine.consensus import ConsensusEngine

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
        self.consensus = ConsensusEngine(api_key=api_key)
        self.topic_logs = "agent-steps"
        self.model = "llama-3.3-70b-versatile"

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

    async def _plan_steps(self, task_id: str, prompt: str) -> List[Dict[str, str]]:
        """Агент розбиває глобальну задачу на логічні кроки (Міні-Ноди)."""
        self._send_to_kafka(task_id, "thought", "Формую динамічний план дій...")
        plan_prompt = f"""
Розбий наступну задачу на 2-4 логічні послідовні кроки.
Задача: {prompt}

Доступні інструменти: {list(self.available_tools.keys())}

Поверни СТРОГО JSON масив:
[
  {{"id": "step_1", "label": "Коротка назва (напр. Пошук даних)", "instruction": "Що конкретно зробити"}}
]
"""
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": plan_prompt}],
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content.strip())
            # Handle cases where LLM wraps array in an object like {"steps": [...]}
            if isinstance(data, dict):
                for key in data.values():
                    if isinstance(key, list):
                        return key
            if isinstance(data, list):
                return data
            return [{"id": "step_1", "label": "Виконання задачі", "instruction": prompt}]
        except Exception as e:
            print(f"Plan error: {e}")
            return [{"id": "step_1", "label": "Виконання", "instruction": prompt}]

    async def _compress_context(self, history: str, new_info: str) -> str:
        """Стискає контекст, залишаючи лише важливі факти."""
        prompt = f"""
Зроби стислий підсумок (Context Compression) попереднього та нового контексту. 
Залиш ТІЛЬКИ важливі факти, код або результати.
Попередній контекст: {history}
Нові дані: {new_info}
"""
        try:
            res = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2
            )
            return res.choices[0].message.content
        except:
            return new_info

    async def run(self, task_id: str, prompt: str):
        """Головний автономний цикл (Live Tracing)."""
        print(f"🚀 Початок автономного виконання задачі: {task_id}")
        
        steps = await self._plan_steps(task_id, prompt)
        accumulated_context = "Початок роботи."

        openai_tools = [t.to_openai_tool() for t in self.available_tools.values()]

        for step in steps:
            step_id = step.get("id", f"step_{int(time.time())}")
            label = step.get("label", "Опрацювання")
            instruction = step.get("instruction", "")

            # Сигнал для Live Tracking на UI
            self._send_to_kafka(task_id, step_type="node_started", content={"node_id": step_id, "label": label}, status="processing")
            
            # Використовуємо Консиліум для аналізу ситуації
            consensus_decision = await self.consensus.get_consensus(f"Контекст: {accumulated_context}\nПоточний крок: {instruction}")
            self._send_to_kafka(task_id, "thought", f"Консиліум вирішив: {consensus_decision[:200]}...")

            # ReAct цикл для виконання конкретного кроку
            messages = [
                {"role": "system", "content": "Ти AI-виконавець. Виріши задачу використовуючи інструменти. Відповідай українською."},
                {"role": "user", "content": f"Контекст: {accumulated_context}\nДиректива Консиліуму: {consensus_decision}\nТвоя задача: {instruction}"}
            ]

            step_result = ""
            for _ in range(5): # Max 5 ітерацій на крок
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
                            self._send_to_kafka(task_id, "action", {"tool": t_name, "args": t_args})
                            
                            observation = ""
                            try:
                                if t_name in self.available_tools:
                                    observation = await self.available_tools[t_name].execute(**t_args)
                                else:
                                    observation = f"Помилка: Інструмент '{t_name}' не знайдено."
                            except Exception as e:
                                observation = f"Помилка інструменту: {e}"
                                
                            self._send_to_kafka(task_id, "observation", observation)
                            messages.append({"role": "tool", "tool_call_id": tc.id, "name": t_name, "content": str(observation)})
                    else:
                        step_result = msg.content
                        break
                except Exception as e:
                    step_result = f"Error during step: {e}"
                    break

            if not step_result:
                step_result = "Ліміт ітерацій вичерпано."

            self._send_to_kafka(task_id, "final_answer", step_result, status="processing")
            
            # Зберігаємо результат в БД та стискаємо контекст
            self.memory.save_node_result(task_id, step_id, step_result)
            accumulated_context = await self._compress_context(accumulated_context, step_result)
            
            # Сигнал завершення ноди
            self._send_to_kafka(task_id, step_type="node_finished", content={"node_id": step_id}, status="processing")

        # Всі кроки виконані
        self._send_to_kafka(task_id, step_type="workflow_completed", content="Автономний запуск успішно завершено.", status="completed")
        print(f"✅ Задачу {task_id} виконано.")
