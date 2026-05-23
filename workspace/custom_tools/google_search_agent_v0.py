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
            description="Агент для пошуку в Google", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs["query"]
        url = f"https://www.google.com/search?q={query}"
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        response = urllib.request.urlopen(request)
        html = response.read().decode("utf-8")
        links = re.findall(r"<a href=\"(.*?)\"", html)
        curl_commands = []
        for link in links:
            if link.startswith("/url"):
                link = link.split("&")[0].replace("/url?q=", "")
                curl_command = f"curl {link}"
                curl_commands.append(curl_command)
        return "\n".join(curl_commands)