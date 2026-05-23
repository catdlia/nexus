import asyncio
import json
from enum import Enum
from typing import List, Dict, Any
from engine.react_loop import AgentEngine
from engine.tool_generator import ToolGenerator
from vector_db.tool_registry import ToolRegistry

class AgentPhase(str, Enum):
    GATHERING = "gathering"       # Phase 0: Requirement intake
    BUILDING_ALPHA = "building"   # Phase 1: Build from existing skills
    ALPHA_TESTING = "testing"     # Phase 1: Assisted testing
    BUILDING_BETA = "beta"        # Phase 2: Custom tool generation
    BETA_TESTING = "beta_testing" # Phase 2: Testing with new tools
    RELEASING = "releasing"       # Phase 3: Docker + K8s + Widget

class DagOrchestrator:
    """
    Фазовий менеджер життєвого циклу агента.
    Керує переходом між Alpha, Beta та Release стадіями.
    """
    def __init__(self, agent_engine: AgentEngine, tool_generator: ToolGenerator, tool_registry: ToolRegistry):
        self.engine = agent_engine
        self.tool_generator = tool_generator
        self.tool_registry = tool_registry

    async def emit_phase_event(self, job_id: str, phase: AgentPhase, data: dict = None):
        """Повідомляє фронтенд про зміну фази через Kafka."""
        payload = {
            "task_id": job_id,
            "step_type": "job_status",
            "phase": phase.value,
            "content": data or {}
        }
        self.engine._send_to_kafka(job_id, "job_status", payload)

    async def run_alpha_phase(self, requirements: dict, job_id: str):
        """Побудова та тестування Alpha-версії (лише існуючі навички)."""
        await self.emit_phase_event(job_id, AgentPhase.BUILDING_ALPHA)
        
        # Симулюємо підготовку
        await asyncio.sleep(2)
        
        # Запуск в основному рушії
        prompt = requirements.get("task_summary", "Виконай задачу")
        await self.emit_phase_event(job_id, AgentPhase.ALPHA_TESTING, {
            "test_endpoint": f"/api/v1/widget/{job_id}",
            "message": "Alpha agent ready for testing."
        })
        
        # Це запускає фоновий процес виконання
        asyncio.create_task(self.engine.run(task_id=job_id, prompt=prompt))

    async def run_beta_phase(self, feedback: str, job_id: str):
        """Побудова Beta-версії (генерація кастомних інструментів)."""
        await self.emit_phase_event(job_id, AgentPhase.BUILDING_BETA)
        
        # Генерація інструмента на основі фідбеку
        tool_name = f"custom_tool_{job_id[:4]}"
        registration_msg = await self.tool_generator.generate_and_register_tool(tool_name, feedback)
        
        await self.emit_phase_event(job_id, AgentPhase.BETA_TESTING, {
            "new_tool": tool_name,
            "status": registration_msg
        })
        
        # Повторний запуск з новим інструментом
        asyncio.create_task(self.engine.run(task_id=job_id, prompt=f"Виконай задачу, використовуючи {tool_name}: {feedback}"))

    async def run_release_phase(self, job_id: str):
        """Фінальний реліз (Docker + K8s + Widget Code)."""
        await self.emit_phase_event(job_id, AgentPhase.RELEASING)
        
        # Симулюємо генерацію артефактів
        await asyncio.sleep(3)
        
        artifacts = {
            "api_key": f"nxs_live_{job_id[:8]}",
            "api_endpoint": f"http://localhost:8000/api/v1/copilot/chat",
            "iframe_code": f'<iframe src="http://localhost:8000/api/v1/widget/{job_id}" width="400" height="600"></iframe>',
            "widget_script": f'<script src="http://localhost:8000/static/widget.js" data-agent="{job_id}"></script>'
        }
        
        self.engine._send_to_kafka(job_id, "workflow_completed", artifacts, status="completed")
        return artifacts
