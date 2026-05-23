from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class SearchAgent(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошуковий запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="search_agent", 
            description="Агент для виконання пошукових запитів", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs.get("query")
        url = f"https://www.google.com/search?q={query}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        links = re.findall(r'<a href="([^"]+)"', html)
        curl_links = [f"curl {link}" for link in links[:3]]
        return "\n".join(curl_links)