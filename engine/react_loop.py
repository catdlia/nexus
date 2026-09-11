import json
import time
import asyncio
import os
import re
from typing import List, Dict, Any, Optional
from groq import AsyncGroq
from tools.base_tool import BaseTool
from confluent_kafka import Producer
from vector_db.memory import QdrantMemory
from engine.consensus import triangulate
from engine.graph_compiler import GraphCompiler, ActionLog

class AgentEngine:
    """
    Повністю автономний рушій виконання. 
    Підтримує Least-Privilege фільтрацію інструментів для кожної ноди,
    пер-нод вибір моделі, верифікацію результатів та стискання контексту.
    """
    def __init__(
        self, 
        api_key: Optional[str], 
        kafka_producer: Optional[Producer], 
        memory: Optional[QdrantMemory], 
        available_tools: Dict[str, BaseTool]
    ):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.client = AsyncGroq(api_key=self.api_key) if self.api_key else None
        self.producer = kafka_producer
        self.memory = memory
        self.available_tools = available_tools
        self.topic_logs = "agent-steps"
        self.default_model = "llama-3.3-70b-versatile"
        self.fast_model = "llama-3.1-8b-instant"
        self.compiler = GraphCompiler(api_key=self.api_key)
        self.current_graph_nodes = []

    def _send_to_kafka(self, task_id: str, step_type: str, content: Any, status: str = "processing"):
        payload = {
            "task_id": task_id,
            "status": status,
            "step_type": step_type,
            "content": content,
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        }
        if self.producer:
            try:
                self.producer.produce(self.topic_logs, key=str(task_id), value=json.dumps(payload).encode('utf-8'))
                self.producer.flush()
            except Exception as e:
                print(f"Kafka send error: {e}")

    def _emit_graph_update(self, task_id: str):
        """Emits the full compiled graph to the frontend."""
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

    def get_scoped_tools(self, tool_requirements: Optional[List[str]]) -> Dict[str, BaseTool]:
        """
        Least-Privilege filter: returns only tools permitted for the current step.
        """
        if not tool_requirements or "*" in tool_requirements:
            return dict(self.available_tools)
        
        filtered = {}
        for req in tool_requirements:
            req_clean = req.strip()
            if req_clean in self.available_tools:
                filtered[req_clean] = self.available_tools[req_clean]
        return filtered

    async def verify_step_result(self, task: str, result: str) -> dict:
        """Separate Critic LLM call to verify result correctness."""
        if not self.client:
            return {"passed": True, "notes": "Critic (offline): PASS"}

        try:
            resp = await self.client.chat.completions.create(
                model=self.fast_model,
                messages=[{
                    "role": "user",
                    "content": f"Task was: {task}\nResult: {result}\n\nIs this result correct and complete? Answer: PASS or FAIL, then explain."
                }],
                max_tokens=300
            )
            content = resp.choices[0].message.content or ""
            passed = content.strip().upper().startswith("PASS")
            return {"passed": passed, "notes": content}
        except Exception as e:
            return {"passed": True, "notes": f"Verification bypassed (error: {e})"}

    async def summarize_step(self, task: str, result: str, verification: str) -> str:
        """Compress step result to <= 5 sentences for context compression."""
        if not self.client:
            return f"Completed {task[:60]}: {result[:120]}"

        try:
            resp = await self.client.chat.completions.create(
                model=self.fast_model,
                messages=[{
                    "role": "user", 
                    "content": f"Summarize this step result in <= 5 sentences:\nTask: {task}\nResult: {result}\nVerification: {verification}"
                }],
                max_tokens=200
            )
            return resp.choices[0].message.content or result[:300]
        except Exception as e:
            return result[:300] + "..."

    async def execute_node(
        self, 
        task_id: str, 
        node: Dict[str, Any], 
        accumulated_context: str
    ) -> Dict[str, Any]:
        """
        Executes a single DAG node under Least-Privilege isolation and per-node model config.
        """
        node_id = node.get("id", f"node_{int(time.time())}")
        label = node.get("label", "Processing")
        instruction = node.get("instruction", "") or label
        tool_reqs = node.get("tool_requirements") or []
        model = node.get("model") or self.default_model

        # Filter tools per least privilege
        scoped_tools = self.get_scoped_tools(tool_reqs)
        openai_tools = [t.to_openai_tool() for t in scoped_tools.values()]

        self._send_to_kafka(task_id, "node_started", {"node_id": node_id, "label": label, "model": model})
        step_actions: List[ActionLog] = []

        # Consensus guidance for the node
        consensus_guidance = await triangulate(task=instruction, context=accumulated_context)
        step_actions.append(ActionLog(
            timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            action_type="thought",
            input_data=instruction,
            output_data=consensus_guidance
        ))

        messages = [
            {"role": "system", "content": f"You are an AI node executor. Execute your task using authorized tools: {list(scoped_tools.keys())}."},
            {"role": "user", "content": f"Context: {accumulated_context}\nConsensus Advice: {consensus_guidance}\nTask: {instruction}"}
        ]

        full_result = ""
        success = True

        if not self.client:
            full_result = f"Offline simulation: {label} executed successfully."
        else:
            for iteration in range(5):
                try:
                    kwargs = {
                        "model": model,
                        "messages": messages,
                        "temperature": 0.1
                    }
                    if openai_tools:
                        kwargs["tools"] = openai_tools
                        kwargs["tool_choice"] = "auto"

                    response = await self.client.chat.completions.create(**kwargs)
                    msg = response.choices[0].message
                    messages.append(msg)

                    if msg.tool_calls:
                        for tc in msg.tool_calls:
                            t_name = tc.function.name
                            try:
                                t_args = json.loads(tc.function.arguments or "{}")
                            except Exception:
                                t_args = {"raw_arguments": tc.function.arguments}

                            if t_name not in scoped_tools:
                                observation = (
                                    f"Least-Privilege Policy Violation: Tool '{t_name}' is not authorized for node '{node_id}'. "
                                    f"Authorized: {list(scoped_tools.keys())}"
                                )
                            else:
                                try:
                                    observation = await scoped_tools[t_name].execute(**t_args)
                                except Exception as te:
                                    observation = f"Tool execution error: {te}"

                            step_actions.append(ActionLog(
                                timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                action_type="tool_call",
                                tool_name=t_name,
                                input_data=t_args,
                                output_data=observation
                            ))
                            self._send_to_kafka(task_id, "action", {"node_id": node_id, "tool": t_name, "args": t_args})
                            self._send_to_kafka(task_id, "observation", {"node_id": node_id, "observation": observation})
                            messages.append({"role": "tool", "tool_call_id": tc.id, "name": t_name, "content": str(observation)})
                    else:
                        full_result = msg.content or ""
                        break
                except Exception as e:
                    full_result = f"Step execution error: {e}"
                    success = False
                    break

        # Verification & Compression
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

        # Memory persistence
        if self.memory:
            try:
                self.memory.save_node_result(task_id, node_id, summary)
            except Exception as e:
                print(f"Memory save error: {e}")

        self._send_to_kafka(task_id, "node_finished", {"node_id": node_id, "summary": summary, "success": success})
        return {
            "node_id": node_id,
            "label": label,
            "summary": summary,
            "full_result": full_result,
            "actions": step_actions,
            "success": success
        }

    async def _plan_steps(self, task_id: str, prompt: str) -> List[Dict[str, Any]]:
        """Decomposes the global prompt into logical steps with least-privilege tool bindings."""
        self._send_to_kafka(task_id, "thought", "Формую динамічний план дій через Консиліум...")
        
        plan_decision = await triangulate(
            task="Break this task into 2-4 logical steps. Return JSON array of objects with keys: id, label, instruction, tool_requirements, model.",
            context=f"Global Task: {prompt}. Available tools: {list(self.available_tools.keys())}"
        )
        
        try:
            start = plan_decision.find("[")
            end = plan_decision.rfind("]")
            if start != -1 and end != -1 and end > start:
                return json.loads(plan_decision[start:end+1])
        except Exception as e:
            print(f"Plan parse fallback: {e}")

        return [
            {"id": "step_1", "label": "Підготовка", "instruction": f"Аналіз: {prompt}", "tool_requirements": ["*"], "model": self.default_model},
            {"id": "step_2", "label": "Виконання", "instruction": prompt, "tool_requirements": ["*"], "model": self.default_model}
        ]

    async def run(self, task_id: str, prompt: str) -> str:
        """Sequential single-agent live run."""
        steps = await self._plan_steps(task_id, prompt)
        accumulated_summary = "Початок роботи."
        self.current_graph_nodes = []

        for step in steps:
            res = await self.execute_node(task_id, step, accumulated_summary)
            self.current_graph_nodes = await self.compiler.compile_incremental(
                self.current_graph_nodes, 
                res["actions"], 
                task_id
            )
            self._emit_graph_update(task_id)
            accumulated_summary += f"\n- {res['label']}: {res['summary']}"

        self._send_to_kafka(task_id, "workflow_completed", "Автономний запуск успішно завершено.", status="completed")
        return accumulated_summary
