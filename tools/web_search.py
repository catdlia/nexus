from tools.base_tool import BaseTool
from duckduckgo_search import DDGS
from typing import Any
import json

class WebSearchTool(BaseTool):
    """
    Інструмент для реального пошуку інформації в інтернеті через DuckDuckGo.
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Пошуковий запит для пошукової системи"
                }
            },
            "required": ["query"]
        }
        super().__init__(
            name="web_search",
            description="Шукає актуальну інформацію в інтернеті. Повертає список сніпетів.",
            parameters_schema=schema
        )

    async def execute(self, query: str) -> str:
        try:
            results = []
            # Використовуємо DuckDuckGo для пошуку (безкоштовно, без API ключів)
            with DDGS() as ddgs:
                for r in ddgs.text(query, max_results=3):
                    results.append({
                        "title": r.get("title"),
                        "body": r.get("body"),
                        "link": r.get("href")
                    })
            
            if not results:
                return f"На жаль, за запитом '{query}' нічого не знайдено."
                
            return json.dumps(results, ensure_ascii=False)
        except Exception as e:
            return f"Помилка під час пошуку: {str(e)}"
