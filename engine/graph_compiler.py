import json
import os
import time
from dataclasses import dataclass, asdict
from typing import List, Dict, Any
from groq import AsyncGroq

@dataclass
class ActionLog:
    timestamp: str
    action_type: str        # "tool_call", "thought", "verification", "summary", "observation"
    tool_name: str | None = None
    input_data: Any = None
    output_data: Any = None
    step_summary: str | None = None

class GraphCompiler:
    """
    Групує мікро-дії агента у логічні високорівневі ноди для візуалізації.
    Використовує LLM для класифікації та іменування нод.
    """
    def __init__(self, api_key: str):
        self.client = AsyncGroq(api_key=api_key)
        self.model = "llama-3.1-8b-instant"

    async def classify_batch_to_node_label(self, actions: List[ActionLog]) -> str:
        """Класифікує групу дій та дає їм зрозумілу назву."""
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
        Для простоти хакатону: кожна група дій у ReAct-кроці = 1 нода.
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
