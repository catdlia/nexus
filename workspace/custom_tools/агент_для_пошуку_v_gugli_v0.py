from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class АгентДляПошукуVGugli(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошукова запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="агент_для_пошуку_v_gugli", 
            description="Агент для пошуку в Google та генерації команди curl", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs["query"]
        url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
        }
        req = urllib.request.Request(url, headers=headers)
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        links = re.findall(r"<a href=\"(.*?)\"", html)
        curl_commands = []
        for link in links:
            if link.startswith("http"):
                curl_command = f"curl -X GET '{link}'"
                curl_commands.append(curl_command)
        return "\n".join(curl_commands)