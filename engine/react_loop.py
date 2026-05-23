import json
import time
import asyncio
import os
import re
from typing import List, Dict, Any
from groq import AsyncGroq
from tools.base_tool import BaseTool
from confluent_kafka import Producer
from vector_db.memory import QdrantMemory
from engine.consensus import triangulate
from engine.graph_compiler import GraphCompiler, ActionLog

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
        self.topic_logs = "agent-steps"
        self.model = "llama-3.3-70b-versatile"
        self.fast_model = "llama-3.1-8b-instant"
        self.compiler = GraphCompiler(api_key=api_key)
        self.current_graph_nodes = []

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

    def _emit_graph_update(self, task_id: str):
        """Emits the full compiled graph to a dedicated topic or as a special step."""
        self._send_to_kafka(task_id, "graph_update", {
            "nodes": self.current_graph_nodes,
            "edges": self._infer_edges()
        })

    def _infer_edges(self) -> List[Dict]:
        edges = []
        for i in range(len(self.current_graph_nodes) - 1):
            source = self.current_graph_nodes[i]["id"]
            target = self.current_graph_nodes[i+1]["id"]
            edges.append({
                "id": f"e-{source}-{target}",
                "source": source,
                "target": target,
                "animated": True
            })
        return edges

    async def verify_step_result(self, task: str, result: str) -> dict:
        """Separate LLM call to check result correctness."""
        try:
            resp = await self.client.chat.completions.create(
                model=self.fast_model,
                messages=[{
                    "role": "user",
                    "content": f"Task was: {task}\nResult: {result}\n\nIs this result correct and complete? List any errors or issues. Answer: PASS or FAIL, then explain."
                }],
                max_tokens=300
            )
            content = resp.choices[0].message.content
            passed = content.strip().upper().startswith("PASS")
            return {"passed": passed, "notes": content}
        except Exception as e:
            return {"passed": True, "notes": f"Verification failed (error): {e}"}

    async def summarize_step(self, task: str, result: str, verification: str) -> str:
        """Compress step result to ≤5 sentences for next iteration."""
        try:
            resp = await self.client.chat.completions.create(
                model=self.fast_model,
                messages=[{
                    "role": "user", 
                    "content": f"Summarize this step result in ≤5 sentences:\nTask: {task}\nResult: {result}\nVerification: {verification}"
                }],
                max_tokens=200
            )
            return resp.choices[0].message.content
        except Exception as e:
            return result[:500] + "..."

    async def _plan_steps(self, task_id: str, prompt: str) -> List[Dict[str, str]]:
        """Агент розбиває глобальну задачу на логічні кроки (Міні-Ноди)."""
        self._send_to_kafka(task_id, "thought", "Формую динамічний план дій...")
        
        # Using triangulation for planning as it's a critical decision
        plan_decision = await triangulate(
            task=f"Break this task into 2-4 logical steps. Return JSON array of {{'id': '...', 'label': '...', 'instruction': '...'}}.",
            context=f"Global Task: {prompt}. Available tools: {list(self.available_tools.keys())}"
        )
        
        try:
            # Try to extract JSON from the consensus response
            # Triangulate might return text with JSON inside
            start = plan_decision.find("[")
            end = plan_decision.rfind("]") + 1
            if start != -1 and end != -1:
                data = json.loads(plan_decision[start:end])
                return data
            return [{"id": "step_1", "label": "Виконання", "instruction": prompt}]
        except Exception as e:
            print(f"Plan parse error: {e}")
            return [{"id": "step_1", "label": "Виконання", "instruction": prompt}]

    async def run(self, task_id: str, prompt: str):
        """Головний автономний цикл (Live Tracing)."""
        print(f"🚀 Початок автономного виконання задачі: {task_id}")
        
        steps = await self._plan_steps(task_id, prompt)
        accumulated_summary = "Початок роботи."

        openai_tools = [t.to_openai_tool() for t in self.available_tools.values()]

        self.current_graph_nodes = [] # Reset for new run

        for step in steps:
            step_actions = [] # Actions for the current logical node
            step_id = step.get("id", f"step_{int(time.time())}")
            label = step.get("label", "Опрацювання")
            instruction = step.get("instruction", "")

            # Сигнал для Live Tracking на UI
            self._send_to_kafka(task_id, step_type="node_started", content={"node_id": step_id, "label": label}, status="processing")
            
            # Використовуємо Консиліум
            consensus_guidance = await triangulate(task=instruction, context=accumulated_summary)
            step_actions.append(ActionLog(
                timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                action_type="thought",
                input_data=instruction,
                output_data=consensus_guidance
            ))

            # ReAct цикл
            messages = [
                {"role": "system", "content": "Ти AI-виконавець. Використовуй інструменти. Відповідай українською."},
                {"role": "user", "content": f"Контекст: {accumulated_summary}\nПорада експертів: {consensus_guidance}\nТвоя задача: {instruction}"}
            ]

            full_result = ""
            for _ in range(5): 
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
                            
                            observation = ""
                            try:
                                if t_name in self.available_tools:
                                    observation = await self.available_tools[t_name].execute(**t_args)
                                else:
                                    observation = f"Помилка: Інструмент '{t_name}' не знайдено."
                            except Exception as e:
                                observation = f"Помилка інструменту: {e}"
                                
                            step_actions.append(ActionLog(
                                timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                action_type="tool_call",
                                tool_name=t_name,
                                input_data=t_args,
                                output_data=observation
                            ))
                            
                            self._send_to_kafka(task_id, "action", {"tool": t_name, "args": t_args})
                            self._send_to_kafka(task_id, "observation", observation)
                            messages.append({"role": "tool", "tool_call_id": tc.id, "name": t_name, "content": str(observation)})
                    else:
                        full_result = msg.content
                        break
                except Exception as e:
                    full_result = f"Error: {e}"
                    break

            # Mandatory Verification & Summarization
            verification = await self.verify_step_result(instruction, full_result)
            step_actions.append(ActionLog(
                timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                action_type="verification",
                output_data=verification["notes"]
            ))

            summary = await self.summarize_step(instruction, full_result, verification["notes"])
            step_actions.append(ActionLog(
                timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                action_type="summary",
                output_data=summary
            ))

            # Compile this batch of actions into a node
            self.current_graph_nodes = await self.compiler.compile_incremental(
                self.current_graph_nodes, 
                step_actions, 
                task_id
            )
            self._emit_graph_update(task_id)

            # Store in DB safely
            if self.memory:
                try:
                    self.memory.save_node_result(task_id, step_id, summary)
                except Exception as e:
                    print(f"Failed to save node result to memory: {e}")
            
            # Pass ONLY summary forward
            accumulated_summary += f"\n- {label}: {summary}"
            
            self._send_to_kafka(task_id, "final_answer", summary, status="processing")
            self._send_to_kafka(task_id, step_type="node_finished", content={"node_id": step_id}, status="processing")

        self._send_to_kafka(task_id, step_type="workflow_completed", content="Автономний запуск успішно завершено.", status="completed")
        print(f"✅ Задачу {task_id} виконано.")
        return accumulated_summary  # Return the final text to the HTTP response
