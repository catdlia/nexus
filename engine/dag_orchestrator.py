import asyncio
import json
import time
from enum import Enum
from typing import List, Dict, Any, Optional
from engine.react_loop import AgentEngine
from engine.tool_generator import ToolGenerator
from engine.graph_compiler import find_parallel_batches, validate_dag
from vector_db.tool_registry import ToolRegistry
from backend.models import NodeStatus

class AgentPhase(str, Enum):
    GATHERING = "gathering"       # Phase 0: Requirement intake
    BUILDING_ALPHA = "building"   # Phase 1: Build from existing skills
    ALPHA_TESTING = "testing"     # Phase 1: Assisted testing
    BUILDING_BETA = "beta"        # Phase 2: Custom tool generation
    BETA_TESTING = "beta_testing" # Phase 2: Testing with new tools
    RELEASING = "releasing"       # Phase 3: Docker + K8s + Widget

class DagOrchestrator:
    """
    Фазовий менеджер життєвого циклу та Розподілений Оркестратор DAG.
    Керує:
    1. Branch Parallelism (паралельний запуск незалежних гілок через asyncio.gather).
    2. Barrier Join (бар'єр синхронізації залежних нод).
    3. Breakpoints (пауза на контрольних точках та відновлення).
    4. Level 2 Self-Healing (динамічна перебудова графа на льоту при збоях).
    """
    def __init__(self, agent_engine: AgentEngine, tool_generator: ToolGenerator, tool_registry: ToolRegistry):
        self.engine = agent_engine
        self.tool_generator = tool_generator
        self.tool_registry = tool_registry
        self.active_breakpoints: Dict[str, Dict[str, Any]] = {}  # job_id -> {event, node_id, approved, feedback}
        self.active_executions: Dict[str, Dict[str, Any]] = {}   # job_id -> execution state

    async def emit_phase_event(self, job_id: str, phase: AgentPhase, data: dict = None):
        """Повідомляє фронтенд про зміну фази через Kafka."""
        payload = {
            "task_id": job_id,
            "step_type": "job_status",
            "phase": phase.value,
            "content": data or {}
        }
        self.engine._send_to_kafka(job_id, "job_status", payload)

    # --- Breakpoint Pause & Resume (TASK-08) ---

    def is_job_paused(self, job_id: str) -> bool:
        return job_id in self.active_breakpoints

    async def pause_for_breakpoint(self, job_id: str, node: Dict[str, Any]):
        """Пауза виконання на брейкпоінті до схвалення людиною."""
        node_id = node.get("id")
        print(f"⏸️ Breakpoint reached on node {node_id} for job {job_id}. Pausing...")
        event = asyncio.Event()
        self.active_breakpoints[job_id] = {
            "event": event,
            "node_id": node_id,
            "approved": True,
            "feedback": None
        }

        self.engine._send_to_kafka(
            job_id, 
            step_type="breakpoint_reached", 
            content={"node_id": node_id, "label": node.get("label"), "instruction": node.get("instruction")},
            status="paused"
        )

        # Чекаємо сигналу відновлення
        await event.wait()
        
        info = self.active_breakpoints.pop(job_id, {"approved": True, "feedback": None})
        print(f"▶️ Resuming job {job_id} on node {node_id}. Approved={info.get('approved')}")
        return info

    def resume_job(self, job_id: str, node_id: Optional[str] = None, approved: bool = True, feedback: Optional[str] = None) -> bool:
        """Відновлює виконання зупиненої задачі."""
        if job_id in self.active_breakpoints:
            bp = self.active_breakpoints[job_id]
            if node_id and bp.get("node_id") and str(node_id) != str(bp.get("node_id")):
                return False
            bp["approved"] = approved
            bp["feedback"] = feedback
            bp["event"].set()
            return True
        return False

    # --- Level 2 Self-Healing: Runtime Graph Rewiring (TASK-16) ---

    async def heal_node_failure(
        self, 
        job_id: str, 
        failed_node: Dict[str, Any], 
        error_details: str, 
        current_nodes: List[Dict[str, Any]], 
        current_edges: List[Dict[str, Any]]
    ) -> tuple[Dict[str, Any], List[Dict[str, Any]], List[Dict[str, Any]]]:
        """
        Рівень 2 Self-Healing: при відмові ноди створюється та вбудовується динамічна нода відновлення (Repair Node).
        """
        failed_id = failed_node.get("id")
        repair_id = f"repair_{failed_id}_{int(time.time() % 1000)}"
        print(f"🛡️ Level 2 Self-Healing activated for failed node '{failed_id}'. Generating repair node '{repair_id}'...")

        repair_node = {
            "id": repair_id,
            "label": f"Відновлення: {failed_node.get('label')}",
            "node_type": "ACTION",
            "model": "llama-3.3-70b-versatile",
            "instruction": f"Діагностика та обхідний шлях для ноди '{failed_id}'. Помилка: {error_details}. Спробуй альтернативний інструмент або адаптуй вхідні дані.",
            "tool_requirements": ["*"],
            "dependencies": [failed_id],
            "status": NodeStatus.RUNNING.value
        }

        # Оновлюємо граф: додаємо нову ноду і спрямовуємо ребро
        updated_nodes = list(current_nodes) + [repair_node]
        updated_edges = list(current_edges)
        updated_edges.append({
            "id": f"e-{failed_id}-{repair_id}",
            "source": failed_id,
            "target": repair_id,
            "animated": True,
            "data": {"type": "self_healing_bypass"}
        })

        # Перенаправляємо вихідні залежності від failed_node до repair_node
        for edge in updated_edges:
            if edge.get("source") == failed_id and edge.get("target") != repair_id:
                edge["source"] = repair_id

        # Оновлюємо dependencies у залежних нодах
        for n in updated_nodes:
            deps = n.get("dependencies")
            if isinstance(deps, list) and failed_id in deps and n.get("id") != repair_id:
                n["dependencies"] = [repair_id if d == failed_id else d for d in deps]

        self.engine._send_to_kafka(
            job_id, 
            step_type="graph_rewired", 
            content={"repaired_node": failed_id, "injected_node": repair_id, "nodes": updated_nodes, "edges": updated_edges},
            status="processing"
        )
        return repair_node, updated_nodes, updated_edges

    # --- DAG Execution with Branch Parallelism & Barrier Join (TASK-13) ---

    async def execute_dag(
        self, 
        job_id: str, 
        nodes: List[Any], 
        edges: List[Any], 
        initial_context: str = ""
    ) -> Dict[str, Any]:
        """
        Повне виконання графа з топологічним сортуванням, паралельними гілками,
        бар'єрами синхронізації, брейкпоінтами та дворівневим самовідновленням.
        """
        # Підтримка як словників, так і моделей Pydantic
        norm_nodes = [n.model_dump() if hasattr(n, "model_dump") else dict(n) for n in nodes]
        norm_edges = [e.model_dump() if hasattr(e, "model_dump") else dict(e) for e in edges]

        if not validate_dag(norm_nodes, norm_edges):
            raise ValueError("Invalid DAG provided: graph contains cycles or invalid dependencies.")

        batches = find_parallel_batches(norm_nodes, norm_edges)
        node_results: Dict[str, Dict[str, Any]] = {}
        accumulated_context = initial_context or "Початок роботи графа."

        self.active_executions[job_id] = {
            "status": "running",
            "batches_count": len(batches),
            "completed_batches": 0
        }

        current_nodes = list(norm_nodes)
        current_edges = list(norm_edges)

        for batch_idx, batch in enumerate(batches):
            print(f"⚡ Batch {batch_idx + 1}/{len(batches)} executing {len(batch)} parallel node(s): {[n.get('id') for n in batch]}")

            # Перевірка на Breakpoint перед запуском нод
            for node in batch:
                if node.get("is_breakpoint"):
                    resume_info = await self.pause_for_breakpoint(job_id, node)
                    if not resume_info.get("approved"):
                        print(f"Node {node.get('id')} rejected by user in breakpoint. Activating Level 2 healing...")
                        node["rejected_feedback"] = resume_info.get("feedback", "Rejected by human reviewer")

            # Виконуємо всі ноди батчу ПАРАЛЕЛЬНО (Branch Parallelism)
            async def run_single_node(node: Dict[str, Any]):
                nid = node.get("id")
                # Barrier Join: контекст збирає результати всіх залежностей
                deps = node.get("dependencies") or []
                node_context = accumulated_context
                if deps:
                    dep_summaries = [f"[{d}]: {node_results[d]['summary']}" for d in deps if d in node_results]
                    if dep_summaries:
                        node_context += "\n" + "\n".join(dep_summaries)

                if node.get("rejected_feedback"):
                    # Level 2 Self-Healing for human-rejected node
                    repair_node, upd_nodes, upd_edges = await self.heal_node_failure(
                        job_id, node, node["rejected_feedback"], current_nodes, current_edges
                    )
                    current_nodes.clear()
                    current_nodes.extend(upd_nodes)
                    current_edges.clear()
                    current_edges.extend(upd_edges)
                    return await self.engine.execute_node(job_id, repair_node, node_context)

                try:
                    res = await self.engine.execute_node(job_id, node, node_context)
                    if not res.get("success"):
                        # Level 2 Self-Healing
                        repair_node, upd_nodes, upd_edges = await self.heal_node_failure(
                            job_id, node, res.get("full_result", "failed"), current_nodes, current_edges
                        )
                        current_nodes.clear()
                        current_nodes.extend(upd_nodes)
                        current_edges.clear()
                        current_edges.extend(upd_edges)
                        repair_res = await self.engine.execute_node(job_id, repair_node, node_context)
                        return repair_res
                    return res
                except Exception as ex:
                    # Level 2 Self-Healing upon unhandled exception
                    repair_node, upd_nodes, upd_edges = await self.heal_node_failure(
                        job_id, node, str(ex), current_nodes, current_edges
                    )
                    current_nodes.clear()
                    current_nodes.extend(upd_nodes)
                    current_edges.clear()
                    current_edges.extend(upd_edges)
                    return await self.engine.execute_node(job_id, repair_node, node_context)

            # BARRIER JOIN: чекаємо завершення ВСІХ нод поточного батчу
            batch_results = await asyncio.gather(*[run_single_node(n) for n in batch], return_exceptions=True)

            for idx, r in enumerate(batch_results):
                node_id = batch[idx].get("id")
                if isinstance(r, dict):
                    node_results[node_id] = r
                    accumulated_context += f"\n- {r.get('label')}: {r.get('summary')}"
                else:
                    node_results[node_id] = {"node_id": node_id, "summary": f"Execution error: {r}", "success": False}

            self.active_executions[job_id]["completed_batches"] = batch_idx + 1

        self.engine._send_to_kafka(job_id, "workflow_completed", "Усі паралельні гілки та ноди успішно виконано.", status="completed")
        return {
            "status": "completed",
            "job_id": job_id,
            "results": node_results,
            "final_summary": accumulated_context
        }

    # --- Phase Management ---

    async def run_alpha_phase(self, requirements: dict, job_id: str):
        """Побудова та тестування Alpha-версії (лише існуючі навички)."""
        await self.emit_phase_event(job_id, AgentPhase.BUILDING_ALPHA)
        await asyncio.sleep(1)
        prompt = requirements.get("task_summary", "Виконай задачу")
        await self.emit_phase_event(job_id, AgentPhase.ALPHA_TESTING, {
            "test_endpoint": f"/api/v1/widget/{job_id}",
            "message": "Alpha agent ready for testing."
        })
        asyncio.create_task(self.engine.run(task_id=job_id, prompt=prompt))

    async def run_beta_phase(self, feedback: str, job_id: str):
        """Побудова Beta-версії (генерація кастомних інструментів)."""
        await self.emit_phase_event(job_id, AgentPhase.BUILDING_BETA)
        tool_name = f"custom_tool_{job_id[:4]}"
        registration_msg = await self.tool_generator.generate_and_register_tool(tool_name, feedback)
        
        await self.emit_phase_event(job_id, AgentPhase.BETA_TESTING, {
            "new_tool": tool_name,
            "status": registration_msg
        })
        asyncio.create_task(self.engine.run(task_id=job_id, prompt=f"Виконай задачу, використовуючи {tool_name}: {feedback}"))

    async def run_release_phase(self, job_id: str):
        """Фінальний реліз (Docker + K8s + Widget Code)."""
        await self.emit_phase_event(job_id, AgentPhase.RELEASING)
        await asyncio.sleep(1)
        
        artifacts = {
            "api_key": f"nxs_live_{job_id[:8]}",
            "api_endpoint": "http://localhost:8000/api/v1/copilot/chat",
            "iframe_code": f'<iframe src="http://localhost:8000/api/v1/widget/{job_id}" width="400" height="600"></iframe>',
            "widget_script": f'<script src="http://localhost:8000/static/widget.js" data-agent="{job_id}"></script>'
        }
        
        self.engine._send_to_kafka(job_id, "workflow_completed", artifacts, status="completed")
        return artifacts
