import pytest
from engine.graph_compiler import (
    validate_dag,
    topological_sort,
    find_parallel_batches,
    GraphCompiler,
    ActionLog
)

def test_validate_dag_linear_and_branching():
    # Linear graph: A -> B -> C
    nodes_linear = [{"id": "A"}, {"id": "B"}, {"id": "C"}]
    edges_linear = [{"source": "A", "target": "B"}, {"source": "B", "target": "C"}]
    assert validate_dag(nodes_linear, edges_linear) is True

    # Diamond graph: A -> B, A -> C, B -> D, C -> D
    nodes_diamond = [{"id": "A"}, {"id": "B"}, {"id": "C"}, {"id": "D"}]
    edges_diamond = [
        {"source": "A", "target": "B"},
        {"source": "A", "target": "C"},
        {"source": "B", "target": "D"},
        {"source": "C", "target": "D"},
    ]
    assert validate_dag(nodes_diamond, edges_diamond) is True

def test_validate_dag_cycles():
    # Direct cycle: A -> B -> A
    nodes_cycle = [{"id": "A"}, {"id": "B"}]
    edges_cycle = [{"source": "A", "target": "B"}, {"source": "B", "target": "A"}]
    assert validate_dag(nodes_cycle, edges_cycle) is False

    # Self-loop: A -> A
    nodes_self = [{"id": "A"}]
    edges_self = [{"source": "A", "target": "A"}]
    assert validate_dag(nodes_self, edges_self) is False

    # 3-node cycle: A -> B -> C -> A
    nodes_triangle = [{"id": "A"}, {"id": "B"}, {"id": "C"}]
    edges_triangle = [
        {"source": "A", "target": "B"},
        {"source": "B", "target": "C"},
        {"source": "C", "target": "A"},
    ]
    assert validate_dag(nodes_triangle, edges_triangle) is False

def test_topological_sort_ordering():
    nodes = [{"id": "A"}, {"id": "B"}, {"id": "C"}, {"id": "D"}]
    edges = [
        {"source": "A", "target": "B"},
        {"source": "A", "target": "C"},
        {"source": "B", "target": "D"},
        {"source": "C", "target": "D"},
    ]
    sorted_nodes = topological_sort(nodes, edges)
    sorted_ids = [n["id"] for n in sorted_nodes]
    
    assert sorted_ids.index("A") < sorted_ids.index("B")
    assert sorted_ids.index("A") < sorted_ids.index("C")
    assert sorted_ids.index("B") < sorted_ids.index("D")
    assert sorted_ids.index("C") < sorted_ids.index("D")

def test_topological_sort_cycle_raises_error():
    nodes = [{"id": "A"}, {"id": "B"}]
    edges = [{"source": "A", "target": "B"}, {"source": "B", "target": "A"}]
    with pytest.raises(ValueError, match="Cycle detected"):
        topological_sort(nodes, edges)

def test_find_parallel_batches():
    # Diamond graph:
    # Layer 0: [A]
    # Layer 1: [B, C] in parallel
    # Layer 2: [D] (barrier join)
    nodes = [{"id": "A"}, {"id": "B"}, {"id": "C"}, {"id": "D"}]
    edges = [
        {"source": "A", "target": "B"},
        {"source": "A", "target": "C"},
        {"source": "B", "target": "D"},
        {"source": "C", "target": "D"},
    ]
    batches = find_parallel_batches(nodes, edges)
    assert len(batches) == 3

    b0_ids = sorted([n["id"] for n in batches[0]])
    b1_ids = sorted([n["id"] for n in batches[1]])
    b2_ids = sorted([n["id"] for n in batches[2]])

    assert b0_ids == ["A"]
    assert b1_ids == ["B", "C"]
    assert b2_ids == ["D"]

def test_find_parallel_batches_disconnected_roots():
    # Two independent parallel chains:
    # Chain 1: A -> B
    # Chain 2: X -> Y
    nodes = [{"id": "A"}, {"id": "B"}, {"id": "X"}, {"id": "Y"}]
    edges = [
        {"source": "A", "target": "B"},
        {"source": "X", "target": "Y"},
    ]
    batches = find_parallel_batches(nodes, edges)
    assert len(batches) == 2

    b0_ids = sorted([n["id"] for n in batches[0]])
    b1_ids = sorted([n["id"] for n in batches[1]])

    assert b0_ids == ["A", "X"]
    assert b1_ids == ["B", "Y"]

def test_graph_compiler_determine_node_type():
    compiler = GraphCompiler(api_key=None)
    
    critic_log = [ActionLog(timestamp="12:00", action_type="verification", output_data="PASS")]
    assert compiler.determine_node_type(critic_log) == "CRITIC"

    summary_log = [ActionLog(timestamp="12:00", action_type="summary", output_data="Short summary")]
    assert compiler.determine_node_type(summary_log) == "SUMMARY"

    tool_log = [ActionLog(timestamp="12:00", action_type="tool_call", tool_name="web_search")]
    assert compiler.determine_node_type(tool_log) == "MAIN"

    default_log = [ActionLog(timestamp="12:00", action_type="thought", input_data="thinking")]
    assert compiler.determine_node_type(default_log) == "UNIVERSAL"

def test_graph_compiler_pydantic_models():
    from backend.models import DAGNode, DAGEdge
    n1 = DAGNode(id="A", label="Node A")
    n2 = DAGNode(id="B", label="Node B", dependencies=["A"])
    e1 = DAGEdge(id="e1", source="A", target="B")

    assert validate_dag([n1, n2], [e1]) is True
    
    sorted_nodes = topological_sort([n1, n2], [e1])
    assert len(sorted_nodes) == 2
    assert sorted_nodes[0].id == "A"
    assert sorted_nodes[1].id == "B"

    batches = find_parallel_batches([n1, n2], [e1])
    assert len(batches) == 2
    assert batches[0][0].id == "A"
    assert batches[1][0].id == "B"

def test_graph_compiler_duplicate_edges_resilience():
    nodes = [{"id": "A"}, {"id": "B"}]
    # Duplicate edge definitions
    edges = [
        {"source": "A", "target": "B"},
        {"source": "A", "target": "B"},
        {"source": "A", "target": "B"}
    ]
    assert validate_dag(nodes, edges) is True
    batches = find_parallel_batches(nodes, edges)
    assert len(batches) == 2
    assert [n["id"] for n in batches[0]] == ["A"]
    assert [n["id"] for n in batches[1]] == ["B"]

def test_graph_compiler_type_hints_clean():
    import typing
    hints = typing.get_type_hints(GraphCompiler.__init__)
    assert "api_key" in hints

@pytest.mark.asyncio
async def test_graph_compiler_incremental_with_dicts():
    compiler = GraphCompiler(api_key=None)
    actions = [
        {"timestamp": "12:00", "action_type": "tool_call", "tool_name": "python_executor"}
    ]
    nodes = await compiler.compile_incremental([], actions, "job_1")
    assert len(nodes) == 1
    assert nodes[0]["node_type"] == "MAIN"
    assert nodes[0]["actions_count"] == 1
