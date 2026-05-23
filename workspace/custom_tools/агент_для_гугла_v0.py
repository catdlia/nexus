from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class АгентДляГугла(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошуковий запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="агент_для_гугла", 
            description="Агент для пошуку в Google та генерації команди curl", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs.get("query")
        url = f"https://www.google.com/search?q={urllib.request.quote(query)}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        req = urllib.request.Request(url, headers=headers)
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        links = re.findall(r"<a href=\"(.*?)\"", html)
        curl_commands = []
        for link in links:
            if link.startswith("/url"):
                link = link.split("&")[0].replace("/url?q=", "")
                curl_command = f"curl -X GET '{link}'"
                curl_commands.append(curl_command)
        return "\n".join(curl_commands)