import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock
from engine.dag_orchestrator import DagOrchestrator, AgentPhase
from engine.react_loop import AgentEngine

@pytest.fixture
def mock_engine():
    engine = MagicMock(spec=AgentEngine)
    engine._send_to_kafka = MagicMock()
    
    async def mock_execute_node(task_id, node, context):
        nid = node.get("id")
        if node.get("fail_first_time"):
            return {
                "node_id": nid,
                "label": node.get("label"),
                "summary": "Tool execution fatal crash",
                "full_result": "Tool execution fatal crash",
                "success": False
            }
        return {
            "node_id": nid,
            "label": node.get("label"),
            "summary": f"Completed node {nid} successfully",
            "full_result": f"Done {nid}",
            "success": True
        }

    engine.execute_node = AsyncMock(side_effect=mock_execute_node)
    return engine

@pytest.fixture
def orchestrator(mock_engine):
    mock_tg = MagicMock()
    mock_tr = MagicMock()
    return DagOrchestrator(agent_engine=mock_engine, tool_generator=mock_tg, tool_registry=mock_tr)

@pytest.mark.asyncio
async def test_branch_parallelism_and_barrier_join(orchestrator, mock_engine):
    # Diamond graph:
    # A -> B, A -> C
    # B -> D, C -> D
    nodes = [
        {"id": "A", "label": "Extract"},
        {"id": "B", "label": "Transform Alpha", "dependencies": ["A"]},
        {"id": "C", "label": "Transform Beta", "dependencies": ["A"]},
        {"id": "D", "label": "Load Aggregation", "dependencies": ["B", "C"]}
    ]
    edges = [
        {"source": "A", "target": "B"},
        {"source": "A", "target": "C"},
        {"source": "B", "target": "D"},
        {"source": "C", "target": "D"}
    ]

    res = await orchestrator.execute_dag(job_id="test_dag_1", nodes=nodes, edges=edges)

    assert res["status"] == "completed"
    assert "A" in res["results"]
    assert "B" in res["results"]
    assert "C" in res["results"]
    assert "D" in res["results"]

    # Barrier Join Verification: Node D's call should have received summaries from B and C
    calls = mock_engine.execute_node.call_args_list
    d_call = [c for c in calls if c[0][1]["id"] == "D"][0]
    d_context = d_call[0][2]
    assert "[B]" in d_context
    assert "[C]" in d_context

@pytest.mark.asyncio
async def test_breakpoint_pause_and_resume(orchestrator):
    nodes = [
        {"id": "step1", "label": "Scrape Data"},
        {"id": "step2", "label": "Deploy Production Code", "is_breakpoint": True, "dependencies": ["step1"]}
    ]
    edges = [{"source": "step1", "target": "step2"}]

    job_id = "job_bp_test"

    # Start DAG execution in background
    exec_task = asyncio.create_task(orchestrator.execute_dag(job_id=job_id, nodes=nodes, edges=edges))

    # Give it a moment to run step1 and hit the breakpoint on step2
    await asyncio.sleep(0.05)
    assert orchestrator.is_job_paused(job_id) is True

    # Resume the breakpoint
    resumed = orchestrator.resume_job(job_id, node_id="step2", approved=True, feedback="LGTM")
    assert resumed is True

    # Execution should now finish
    res = await exec_task
    assert res["status"] == "completed"
    assert orchestrator.is_job_paused(job_id) is False

@pytest.mark.asyncio
async def test_level_2_self_healing_runtime_graph_rewiring(orchestrator):
    failed_node = {"id": "flaky_node", "label": "Flaky Scraper", "dependencies": ["root"]}
    nodes = [
        {"id": "root", "label": "Init"},
        failed_node,
        {"id": "downstream", "label": "Save", "dependencies": ["flaky_node"]}
    ]
    edges = [
        {"source": "root", "target": "flaky_node"},
        {"source": "flaky_node", "target": "downstream"}
    ]

    repair_node, updated_nodes, updated_edges = await orchestrator.heal_node_failure(
        job_id="heal_job",
        failed_node=failed_node,
        error_details="Target site returned HTTP 429 Too Many Requests",
        current_nodes=nodes,
        current_edges=edges
    )

    assert repair_node["id"].startswith("repair_flaky_node")
    assert any(n["id"] == repair_node["id"] for n in updated_nodes)
    
    # Downstream edge should have been rewired from flaky_node to repair_node
    downstream_edge = [e for e in updated_edges if e.get("target") == "downstream"][0]
    assert downstream_edge["source"] == repair_node["id"]

@pytest.mark.asyncio
async def test_dag_orchestrator_pydantic_nodes(orchestrator):
    from backend.models import DAGNode, DAGEdge
    n1 = DAGNode(id="p_root", label="Start Step")
    n2 = DAGNode(id="p_child", label="End Step", dependencies=["p_root"])
    e1 = DAGEdge(id="e_p", source="p_root", target="p_child")

    res = await orchestrator.execute_dag(job_id="job_pydantic", nodes=[n1, n2], edges=[e1])
    assert res["status"] == "completed"
    assert "p_root" in res["results"]
    assert "p_child" in res["results"]

@pytest.mark.asyncio
async def test_breakpoint_resume_node_id_mismatch(orchestrator):
    nodes = [{"id": "step_a", "label": "Step A", "is_breakpoint": True}]
    job_id = "job_bp_mismatch"

    task = asyncio.create_task(orchestrator.execute_dag(job_id=job_id, nodes=nodes, edges=[]))
    await asyncio.sleep(0.05)
    assert orchestrator.is_job_paused(job_id) is True

    # Trying to resume with wrong node_id should fail
    resumed = orchestrator.resume_job(job_id, node_id="wrong_node_id", approved=True)
    assert resumed is False
    assert orchestrator.is_job_paused(job_id) is True

    # Resuming with correct node_id should succeed
    resumed_correct = orchestrator.resume_job(job_id, node_id="step_a", approved=True)
    assert resumed_correct is True
    await task
    assert orchestrator.is_job_paused(job_id) is False

@pytest.mark.asyncio
async def test_breakpoint_human_rejection_triggers_self_healing(orchestrator):
    nodes = [{"id": "step_reject", "label": "Suspect Node", "is_breakpoint": True}]
    job_id = "job_bp_reject"

    task = asyncio.create_task(orchestrator.execute_dag(job_id=job_id, nodes=nodes, edges=[]))
    await asyncio.sleep(0.05)
    assert orchestrator.is_job_paused(job_id) is True

    # Reject with specific human feedback
    resumed = orchestrator.resume_job(
        job_id, 
        node_id="step_reject", 
        approved=False, 
        feedback="Unsafe script - use sandboxed runner"
    )
    assert resumed is True
    res = await task
    assert res["status"] == "completed"
