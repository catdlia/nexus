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
