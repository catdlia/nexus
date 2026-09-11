import json
import os
import time
from dataclasses import dataclass, asdict, is_dataclass
from typing import List, Dict, Any, Set, Optional
from groq import AsyncGroq

@dataclass
class ActionLog:
    timestamp: str
    action_type: str        # "tool_call", "thought", "verification", "summary", "observation"
    tool_name: str | None = None
    input_data: Any = None
    output_data: Any = None
    step_summary: str | None = None

def _get_field(obj: Any, key: str, default: Any = None) -> Any:
    """Safely extracts field from either a dict or an object/Pydantic model."""
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)

def _build_adj_list(nodes: List[Any], edges: List[Any]) -> tuple[Dict[str, List[str]], Dict[str, int], Dict[str, Any]]:
    """Helper to build adjacency list, in-degree map, and node lookup supporting both dicts and Pydantic models."""
    node_map = {}
    for n in nodes:
        nid = _get_field(n, "id")
        if nid is not None:
            node_map[str(nid)] = n

    adj: Dict[str, List[str]] = {nid: [] for nid in node_map}
    in_degree: Dict[str, int] = {nid: 0 for nid in node_map}

    # Edges explicitly defined
    for edge in edges:
        u = str(_get_field(edge, "source"))
        v = str(_get_field(edge, "target"))
        if u in node_map and v in node_map and v not in adj[u]:
            adj[u].append(v)
            in_degree[v] = in_degree.get(v, 0) + 1

    # Also check dependencies list on node if present
    for nid, node in node_map.items():
        deps = _get_field(node, "dependencies") or []
        for dep in deps:
            u = str(dep)
            if u in node_map and nid not in adj[u]:
                adj[u].append(nid)
                in_degree[nid] = in_degree.get(nid, 0) + 1

    return adj, in_degree, node_map

def validate_dag(nodes: List[Dict[str, Any]], edges: List[Dict[str, Any]]) -> bool:
    """
    Validates that the provided graph is a valid Directed Acyclic Graph (DAG).
    Returns True if valid (no cycles), False otherwise.
    """
    if not nodes:
        return True

    adj, in_degree, node_map = _build_adj_list(nodes, edges)

    # Kahn's algorithm for cycle detection
    queue = [nid for nid, deg in in_degree.items() if deg == 0]
    visited_count = 0

    while queue:
        curr = queue.pop(0)
        visited_count += 1
        for neighbor in adj.get(curr, []):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    return visited_count == len(node_map)

def topological_sort(nodes: List[Dict[str, Any]], edges: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Returns nodes in topological execution order.
    Raises ValueError if a cycle is detected.
    """
    if not nodes:
        return []

    adj, in_degree, node_map = _build_adj_list(nodes, edges)

    queue = [nid for nid, deg in in_degree.items() if deg == 0]
    result = []

    while queue:
        # Sort queue for deterministic ordering
        queue.sort()
        curr = queue.pop(0)
        result.append(node_map[curr])

        for neighbor in adj.get(curr, []):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(result) != len(node_map):
        raise ValueError("Cycle detected in DAG: Graph cannot be topologically sorted.")

    return result

def find_parallel_batches(nodes: List[Dict[str, Any]], edges: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
    """
    Groups nodes into parallel execution batches/layers.
    Nodes within the same batch have zero mutual dependencies and all their
    preceding dependencies satisfied by previous batches.
    Raises ValueError if a cycle is detected.
    """
    if not nodes:
        return []

    adj, in_degree, node_map = _build_adj_list(nodes, edges)

    # Track remaining in-degree
    current_in_degrees = dict(in_degree)
    batches: List[List[Dict[str, Any]]] = []
    processed_count = 0

    while True:
        # Collect all nodes ready for this layer (in-degree == 0 and not yet processed)
        current_batch_ids = [
            nid for nid, deg in current_in_degrees.items() 
            if deg == 0
        ]
        
        if not current_batch_ids:
            break

        current_batch_ids.sort()
        current_batch_nodes = [node_map[nid] for nid in current_batch_ids]
        batches.append(current_batch_nodes)
        processed_count += len(current_batch_ids)

        # Remove processed nodes from candidate map
        for nid in current_batch_ids:
            del current_in_degrees[nid]

        # Decrement in-degree for downstream neighbors
        for nid in current_batch_ids:
            for neighbor in adj.get(nid, []):
                if neighbor in current_in_degrees:
                    current_in_degrees[neighbor] -= 1

    if processed_count != len(node_map):
        raise ValueError("Cycle detected in DAG: Cannot resolve parallel batches.")

    return batches


class GraphCompiler:
    """
    Групує мікро-дії агента у логічні високорівневі ноди для візуалізації.
    Використовує LLM для класифікації та іменування нод.
    """
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.client = AsyncGroq(api_key=self.api_key) if self.api_key else None
        self.model = "llama-3.1-8b-instant"

    async def classify_batch_to_node_label(self, actions: List[Any]) -> str:
        """Класифікує групу дій та дає їм зрозумілу назву."""
        if not self.client:
            return "Опрацювання даних"
            
        summary = "\n".join([f"- {_get_field(a, 'action_type')}: {str(_get_field(a, 'tool_name') or '')}" for a in actions])
        prompt = f"""
Проаналізуй список дій AI-агента і дай цій групі дій одну коротку назву (2-4 слова) українською мовою.
Назва має описувати суть етапу (наприклад: "Збір ринкових даних", "Аналіз логів", "Валідація результату").

Список дій:
{summary}

Назва:"""
        try:
            resp = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=20,
                temperature=0.0
            )
            return resp.choices[0].message.content.strip().strip('"')
        except:
            return "Опрацювання даних"

    def determine_node_type(self, actions: List[Any]) -> str:
        """Визначає тип ноди на основі складу дій."""
        types = [_get_field(a, "action_type") for a in actions]
        if "verification" in types: return "CRITIC"
        if "summary" in types: return "SUMMARY"
        if any(_get_field(a, "tool_name") for a in actions): return "MAIN"
        return "UNIVERSAL"

    async def compile_incremental(self, current_nodes: List[Dict], new_actions: List[Any], job_id: str) -> List[Dict]:
        """
        Додає нову ноду або оновлює існуючу на основі нових логів.
        Кожна група дій у ReAct-кроці = 1 нода.
        """
        if not new_actions:
            return current_nodes

        label = await self.classify_batch_to_node_label(new_actions)
        node_type = self.determine_node_type(new_actions)
        
        serialized_actions = []
        for a in new_actions:
            if is_dataclass(a):
                serialized_actions.append(asdict(a))
            elif isinstance(a, dict):
                serialized_actions.append(dict(a))
            else:
                serialized_actions.append(getattr(a, "__dict__", str(a)))

        new_node = {
            "id": f"node_{len(current_nodes)}",
            "label": label,
            "node_type": node_type,
            "actions": serialized_actions,
            "actions_count": len(new_actions),
            "status": "completed"
        }
        
        return current_nodes + [new_node]
