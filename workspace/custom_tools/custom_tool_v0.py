from tools.base_tool import BaseTool
import urllib.request
import json

class CustomTool(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL для запиту"},
                "user_agent": {"type": "string", "description": "User-Agent для запиту"}
            },
            "required": ["url", "user_agent"]
        }
        super().__init__(
            name="custom_tool", 
            description="Інструмент для запиту з передачею User-Agent", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        url = kwargs.get("url")
        user_agent = kwargs.get("user_agent")
        req = urllib.request.Request(url, headers={"User-Agent": user_agent})
        response = urllib.request.urlopen(req)
        return response.read().decode("utf-8")