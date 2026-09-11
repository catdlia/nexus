import pytest
from vector_db.tool_registry import ToolRegistry
from vector_db.memory import QdrantMemory
from tools.web_search import WebSearchTool
from tools.python_executor import PythonExecutorTool
from tools.file_system import FileSystemTool
from tools.http_request import HttpTool
from engine.react_loop import AgentEngine

def test_tool_registry_in_memory_fallback():
    # Force in-memory mode
    registry = ToolRegistry(force_in_memory=True)
    assert registry._in_memory is True

    web_tool = WebSearchTool()
    py_tool = PythonExecutorTool()

    registry.register_tool(web_tool)
    registry.register_tool(py_tool)

    # Retrieval by schema
    schema = registry.get_tool_schema("web_search")
    assert schema is not None
    assert schema["type"] == "function"
    assert schema["function"]["name"] == "web_search"

    # Search for tools
    results = registry.find_tools_for_task("search the internet for news", top_k=2)
    assert len(results) > 0
    assert any(r["name"] == "web_search" for r in results)

def test_tool_registry_get_tools_for_step_least_privilege():
    registry = ToolRegistry(force_in_memory=True)
    registry.register_tool(WebSearchTool())
    registry.register_tool(PythonExecutorTool())
    registry.register_tool(FileSystemTool())

    # Only request python_executor
    scoped = registry.get_tools_for_step(
        step_description="Calculate mathematical series",
        required_tools=["python_executor"]
    )
    assert len(scoped) == 1
    assert scoped[0]["function"]["name"] == "python_executor"

    # Wildcard request
    all_scoped = registry.get_tools_for_step(
        step_description="General task",
        required_tools=["*"]
    )
    assert len(all_scoped) >= 1

def test_agent_engine_least_privilege_filtering():
    tools = {
        "web_search": WebSearchTool(),
        "python_executor": PythonExecutorTool(),
        "file_system": FileSystemTool(),
        "http_request": HttpTool()
    }
    engine = AgentEngine(
        api_key=None,
        kafka_producer=None,
        memory=None,
        available_tools=tools
    )

    # Scoped to web_search and http_request only
    scoped = engine.get_scoped_tools(["web_search", "http_request"])
    assert len(scoped) == 2
    assert "web_search" in scoped
    assert "http_request" in scoped
    assert "python_executor" not in scoped
    assert "file_system" not in scoped

    # Wildcard allows all
    wildcard_scoped = engine.get_scoped_tools(["*"])
    assert len(wildcard_scoped) == 4

def test_qdrant_memory_in_memory_fallback():
    memory = QdrantMemory(force_in_memory=True)
    assert memory._in_memory is True

    memory.save_node_result("task_001", "node_alpha", "Found 42 relevant companies.")
    memory.save_node_result("task_001", "node_beta", "Calculated median revenue: $5M.")
    memory.save_node_result("task_002", "node_x", "Unrelated job data.")

    context = memory.get_task_context("task_001")
    assert "node_alpha" in context
    assert "Found 42 relevant companies" in context
    assert "node_beta" in context
    assert "Unrelated job data" not in context
