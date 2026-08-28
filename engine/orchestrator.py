import json
import asyncio
from typing import List, Dict, Any, Optional
from groq import Groq
from tools.base_tool import BaseTool
from confluent_kafka import Producer, Consumer
import time
import uuid
import os

class NexusOrchestrator:
    """
    NEXUS AGENT Orchestrator (MAIN node).
    Responsible for task decomposition and graph execution.
    """
    def __init__(self, api_key: str, tools: List[BaseTool], kafka_producer: Producer):
        self.client = Groq(api_key=api_key)
        self.tools = {t.name: t for t in tools}
        self.openai_tools = [t.to_openai_tool() for t in tools]
        self.producer = kafka_producer
        self.model = "llama-3.3-70b-versatile"
        self.topic_events = "nexus_events"
        self.topic_tasks = "nexus_tasks"
        self.topic_results = "nexus_results"
        
        # Internal consumer for results
        self.kafka_servers = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')

    def _log_event(self, job_id: str, node_id: str, event_type: str, content: Any):
        payload = {
            "job_id": job_id,
            "node_id": node_id,
            "type": event_type,
            "content": content,
            "timestamp": time.time()
        }
        self.producer.produce(self.topic_events, key=job_id, value=json.dumps(payload))
        self.producer.flush()

    async def plan_and_execute(self, user_prompt: str, context: Optional[str] = None):
        job_id = f"job-{uuid.uuid4().hex[:8]}"
        self._log_event(job_id, "SYSTEM", "PLANNING_STARTED", user_prompt)
        
        try:
            # Phase 1: Decomposition
            plan_prompt = f"""
            You are the NEXUS Orchestrator. Decompose the following user request into a sequence of steps.
            User Request: {user_prompt}
            Context: {context or 'None'}
            
            Respond ONLY with a JSON list of tasks. Each task should have:
            - id: unique string
            - type: MAIN, ACTION, or SUMMARY
            - prompt: instructions for this step
            """
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": plan_prompt}],
                response_format={"type": "json_object"}
            )
            
            plan = json.loads(response.choices[0].message.content)
            tasks = plan.get("tasks", [])
            self._log_event(job_id, "SYSTEM", "PLAN_GENERATED", tasks)

            # Phase 2: Execution Loop
            results = {}
            for task in tasks:
                node_id = task["id"]
                self._log_event(job_id, node_id, "EXECUTION_STARTED", task["prompt"])
                
                if task["type"] == "ACTION":
                    # Delegate to Worker via Kafka
                    res = await self._delegate_to_worker(job_id, node_id, task["prompt"])
                else:
                    # Standard LLM reasoning
                    res = await self._execute_reasoning(node_id, task["prompt"], results)
                
                results[node_id] = res
                self._log_event(job_id, node_id, "EXECUTION_COMPLETED", res)

            self._log_event(job_id, "SYSTEM", "WORKFLOW_COMPLETED", results)
            return results
        except Exception as e:
            self._log_event(job_id, "SYSTEM", "ERROR", str(e))
            raise e

    async def _execute_reasoning(self, node_id: str, prompt: str, history: Dict):
        messages = [
            {"role": "system", "content": "You are a specialized NEXUS node. Focus on your specific task. Previous results are available for context."},
            {"role": "user", "content": f"Task: {prompt}\nContext: {json.dumps(history)}"}
        ]
        resp = self.client.chat.completions.create(model=self.model, messages=messages)
        return resp.choices[0].message.content

    async def _delegate_to_worker(self, job_id: str, node_id: str, prompt: str):
        """
        Dispatches a task to the worker and waits for a result.
        """
        task_id = f"{job_id}-{node_id}"
        payload = {
            "task_id": task_id,
            "job_id": job_id,
            "node_id": node_id,
            "prompt": prompt
        }
        
        # 1. Send Task
        self.producer.produce(self.topic_tasks, key=task_id, value=json.dumps(payload))
        self.producer.flush()
        
        # 2. Wait for Result
        conf = {
            'bootstrap.servers': self.kafka_servers,
            'group.id': f'orchestrator-waiter-{task_id}',
            'auto.offset.reset': 'latest'
        }
        consumer = Consumer(conf)
        consumer.subscribe([self.topic_results])
        
        timeout = 60 # 60 seconds timeout
        start_wait = time.time()
        
        try:
            while time.time() - start_wait < timeout:
                msg = await asyncio.to_thread(consumer.poll, 1.0)
                if msg is None: continue
                if msg.error(): continue
                
                result_data = json.loads(msg.value().decode('utf-8'))
                if result_data.get('task_id') == task_id:
                    return result_data.get('result')
            
            return "Error: Action execution timed out."
        finally:
            consumer.close()
