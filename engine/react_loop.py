import json
import time
from typing import List, Dict, Any, Optional
from groq import AsyncGroq
from tools.base_tool import BaseTool
from confluent_kafka import Producer
from vector_db.memory import QdrantMemory

class AgentEngine:
    """
    Оновлений Agent Engine з реальною підтримкою виконання інструментів.
    """
    def __init__(self, api_key: str, kafka_producer: Producer, memory: QdrantMemory, available_tools: Dict[str, BaseTool]):
        self.client = AsyncGroq(api_key=api_key)
        self.producer = kafka_producer
        self.memory = memory
        self.available_tools = available_tools
        self.topic_logs = "agent-steps"
        self.model = "llama-3.3-70b-versatile"
        
        self.node_prompts = {
            "MAIN": "Ти головний координатор. Керуй потоком та аналізуй загальний прогрес.",
            "ACTION_EXECUTOR": "Ти виконавець. Використовуй інструменти (Python, файли, HTTP) для реалізації задачі.",
            "CRITIC": "Ти валідатор. Твоя задача - перевірити результат попередньої ноди на основі наданого контексту. Поверни 'PASS' або зауваження.",
            "SUMMARY": "Ти аналітик. Синтезуй фінальний звіт на основі всіх попередніх результатів."
        }

    def _send_to_kafka(self, task_id: str, step_type: str, content: Any, status: str = "processing"):
        payload = {
            "task_id": task_id,
            "status": status,
            "step_type": step_type,
            "content": content,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
        self.producer.produce(self.topic_logs, key=task_id, value=json.dumps(payload).encode('utf-8'))
        self.producer.flush()

    async def run(self, task_id: str, prompt: str, node_type: str = "MAIN", tools: List[Dict[str, Any]] = None, max_steps: int = 10):
        """
        Запускає ReAct-цикл. Виконує реальні виклики інструментів.
        """
        history_context = self.memory.get_task_context(task_id)
        
        base_role = self.node_prompts.get(node_type, "Ти AI-агент.")
        system_content = f"""
{base_role}
Завжди відповідай українською мовою.

{history_context}

Поточна підзадача: {prompt}
"""
        
        messages = [{"role": "system", "content": system_content}]
        messages.append({"role": "user", "content": prompt})
        
        step = 0
        final_answer = ""
        
        while step < max_steps:
            step += 1
            try:
                self._send_to_kafka(task_id, "thought", f"[{node_type}] Крок {step}. Аналізую...")

                response = await self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    tools=tools if tools else None,
                    tool_choice="auto" if tools else None,
                    temperature=0.1
                )
                
                msg = response.choices[0].message
                messages.append(msg)

                if msg.tool_calls:
                    for tc in msg.tool_calls:
                        tool_name = tc.function.name
                        function_args = json.loads(tc.function.arguments)
                        
                        self._send_to_kafka(task_id, "action", {"tool": tool_name, "args": function_args})
                        
                        # Реальне виконання інструменту
                        observation = ""
                        try:
                            if tool_name in self.available_tools:
                                tool_instance = self.available_tools[tool_name]
                                # Виконуємо інструмент, передаючи розпарсені аргументи
                                observation = await tool_instance.execute(**function_args)
                            else:
                                observation = f"Помилка: Інструмент '{tool_name}' не знайдено серед доступних."
                        except Exception as tool_error:
                            # Перехоплюємо помилки всередині інструменту (наприклад, syntax error у Python коді)
                            observation = f"Помилка під час виконання інструменту {tool_name}: {str(tool_error)}\nВиправ помилку і спробуй ще раз."
                            
                        self._send_to_kafka(task_id, "observation", observation)
                        
                        messages.append({"role": "tool", "tool_call_id": tc.id, "name": tool_name, "content": str(observation)})
                else:
                    final_answer = msg.content
                    if final_answer:
                        break
            except Exception as e:
                final_answer = f"Error: {str(e)}"
                break
        
        if final_answer:
            self.memory.save_node_result(task_id, node_type, final_answer)
            self._send_to_kafka(task_id, "final_answer", final_answer, status="completed")
            
        return final_answer
