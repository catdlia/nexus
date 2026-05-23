from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class GoogleSearchAgent(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошуковий запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="google_search_agent", 
            description="Агент для здійснення пошуку в Google", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs.get("query")
        url = f"https://www.google.com/search?q={query}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        req = urllib.request.Request(url, headers=headers)
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        links = re.findall(r'<a href="([^"]+)"', html)
        results = []
        for link in links:
            if link.startswith("/url"):
                results.append(link.split("&")[0].replace("/url?q=", ""))
        curl_commands = []
        for result in results:
            curl_commands.append(f"curl {result}")
        return "\n".join(curl_commands)