from tools.base_tool import BaseTool
import urllib.request
import json
import re
import os

class АгентДляГуглПошуку(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Пошукова запит"}
            },
            "required": ["query"]
        }
        super().__init__(
            name="агент_для_гугл_пошуку", 
            description="Агент для пошуку в Google та генерації curl-запиту", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        query = kwargs["query"]
        url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        req = urllib.request.Request(url, headers=headers)
        response = urllib.request.urlopen(req)
        html = response.read().decode("utf-8")
        curl_command = f"curl -X GET '{url}' -H 'User-Agent: {headers['User-Agent']}'"
        return curl_command