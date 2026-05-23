from tools.base_tool import BaseTool
import urllib.request
import json

class HttpRequestSender(BaseTool):
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "URL для запиту"},
                "method": {"type": "string", "description": "Метод запиту (GET, POST, PUT, DELETE)"},
                "user_agent": {"type": "string", "description": "User-Agent"},
                "data": {"type": "string", "description": "Дані для запиту"}
            },
            "required": ["url", "method", "user_agent"]
        }
        super().__init__(
            name="http_request_sender", 
            description="Інструмент для відправки HTTP-запитів з передачею User-Agent", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        url = kwargs.get("url")
        method = kwargs.get("method")
        user_agent = kwargs.get("user_agent")
        data = kwargs.get("data")

        req = urllib.request.Request(url, data=data.encode() if data else None)
        req.add_header("User-Agent", user_agent)
        req.method = method

        try:
            response = urllib.request.urlopen(req)
            return json.dumps({
                "status": response.getcode(),
                "reason": response.reason,
                "data": response.read().decode()
            })
        except Exception as e:
            return json.dumps({
                "error": str(e)
            })