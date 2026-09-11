import pytest
from backend.models import (
    DAGNode, DAGEdge, DAGProposal,
    WidgetMetric, WidgetTable, WidgetChart, WidgetData,
    BreakpointResumeRequest, NodeStatus
)

def test_dag_node_creation():
    node = DAGNode(
        id="node_1",
        label="Fetch Market Data",
        node_type="MAIN",
        model="llama-3.3-70b-versatile",
        instruction="Use web search to find current GPU market prices",
        tool_requirements=["web_search"],
        dependencies=[],
        is_breakpoint=True
    )
    assert node.id == "node_1"
    assert node.label == "Fetch Market Data"
    assert node.is_breakpoint is True
    assert node.status == NodeStatus.PENDING
    assert node.tool_requirements == ["web_search"]

def test_dag_edge_creation():
    edge = DAGEdge(
        id="e-1-2",
        source="node_1",
        target="node_2",
        animated=True,
        label="Context Transfer"
    )
    assert edge.id == "e-1-2"
    assert edge.source == "node_1"
    assert edge.target == "node_2"
    assert edge.animated is True

def test_dag_proposal_validation():
    n1 = DAGNode(id="n1", label="Step 1")
    n2 = DAGNode(id="n2", label="Step 2", dependencies=["n1"])
    e1 = DAGEdge(id="e1", source="n1", target="n2")

    proposal = DAGProposal(
        name="Market Analysis Workflow",
        description="Autonomous workflow analyzing AI GPU market",
        nodes=[n1, n2],
        edges=[e1],
        tool_requirements=["web_search", "python_executor"]
    )
    assert proposal.name == "Market Analysis Workflow"
    assert len(proposal.nodes) == 2
    assert len(proposal.edges) == 1
    assert "web_search" in proposal.tool_requirements

def test_widget_data_schemas():
    metric = WidgetMetric(label="Throughput", value="1.2k req/s", change="+12%", trend="up")
    assert metric.label == "Throughput"
    assert metric.trend == "up"

    table = WidgetTable(
        headers=["ID", "Name", "Status"],
        rows=[[1, "Task A", "DONE"], [2, "Task B", "RUNNING"]]
    )
    assert len(table.headers) == 3
    assert len(table.rows) == 2

    chart = WidgetChart(
        chart_type="bar",
        labels=["Q1", "Q2"],
        datasets=[{"label": "Revenue", "data": [100, 150]}]
    )
    assert chart.chart_type == "bar"
    assert len(chart.labels) == 2

    widget = WidgetData(
        job_id="job_xyz",
        title="Agent KPI Dashboard",
        summary="Analytics summary",
        metrics=[metric],
        table=table,
        chart=chart,
        actions=["Export", "Share"]
    )
    assert widget.job_id == "job_xyz"
    assert len(widget.metrics) == 1
    assert widget.table.rows[0][1] == "Task A"

def test_breakpoint_resume_request():
    req = BreakpointResumeRequest(
        job_id="job-123",
        node_id="node-critic",
        approved=True,
        feedback="Looks solid, continue."
    )
    assert req.job_id == "job-123"
    assert req.approved is True
    assert req.feedback == "Looks solid, continue."
