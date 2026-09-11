import json
import os
import time
from dataclasses import dataclass, asdict
from typing import List, Dict, Any, Set
from groq import AsyncGroq

@dataclass
class ActionLog:
    timestamp: str
    action_type: str        # "tool_call", "thought", "verification", "summary", "observation"
    tool_name: str | None = None
    input_data: Any = None
    output_data: Any = None
    step_summary: str | None = None

def _build_adj_list(nodes: List[Dict[str, Any]], edges: List[Dict[str, Any]]) -> tuple[Dict[str, List[str]], Dict[str, int], Dict[str, Dict[str, Any]]]:
    """Helper to build adjacency list, in-degree map, and node lookup."""
    node_map = {str(n.get("id")): n for n in nodes if n.get("id") is not None}
    adj: Dict[str, List[str]] = {nid: [] for nid in node_map}
    in_degree: Dict[str, int] = {nid: 0 for nid in node_map}

    # Edges explicitly defined
    for edge in edges:
        u = str(edge.get("source"))
        v = str(edge.get("target"))
        if u in node_map and v in node_map:
            adj[u].append(v)
            in_degree[v] = in_degree.get(v, 0) + 1

    # Also check dependencies list on node if present
    for nid, node in node_map.items():
        deps = node.get("dependencies") or []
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

    async def classify_batch_to_node_label(self, actions: List[ActionLog]) -> str:
        """Класифікує групу дій та дає їм зрозумілу назву."""
        if not self.client:
            return "Опрацювання даних"
            
        summary = "\n".join([f"- {a.action_type}: {str(a.tool_name or '')}" for a in actions])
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

    def determine_node_type(self, actions: List[ActionLog]) -> str:
        """Визначає тип ноди на основі складу дій."""
        types = [a.action_type for a in actions]
        if "verification" in types: return "CRITIC"
        if "summary" in types: return "SUMMARY"
        if any(a.tool_name for a in actions): return "MAIN"
        return "UNIVERSAL"

    async def compile_incremental(self, current_nodes: List[Dict], new_actions: List[ActionLog], job_id: str) -> List[Dict]:
        """
        Додає нову ноду або оновлює існуючу на основі нових логів.
        Кожна група дій у ReAct-кроці = 1 нода.
        """
        if not new_actions:
            return current_nodes

        label = await self.classify_batch_to_node_label(new_actions)
        node_type = self.determine_node_type(new_actions)
        
        new_node = {
            "id": f"node_{len(current_nodes)}",
            "label": label,
            "node_type": node_type,
            "actions": [asdict(a) for a in new_actions],
            "actions_count": len(new_actions),
            "status": "completed"
        }
        
        return current_nodes + [new_node]
