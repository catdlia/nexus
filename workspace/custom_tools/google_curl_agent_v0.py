from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class GoogleCurlAgent(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошуковий запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="google_curl_agent", 
            description="Створення агента, який шукає в Google і генерує curl-запит на основі перших 3 сайтів, що трапляються", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs.get("query")
        url = f"https://www.google.com/search?q={query}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        links = re.findall(r"<a href=\"/url\?q=(.*?)&", html)
        curl_commands = []
        for link in links[:3]:
            curl_commands.append(f"curl {link}")
        return "\n".join(curl_commands)