import urllib.request
import urllib.parse
import json
from tools.base_tool import BaseTool
from typing import Any

class HttpTool(BaseTool):
    """
    Інструмент для виконання HTTP-запитів до зовнішніх API.
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "Повний URL для запиту"
                },
                "method": {
                    "type": "string",
                    "enum": ["GET", "POST"],
                    "description": "HTTP метод"
                },
                "headers": {
                    "type": "object",
                    "description": "Словник заголовків (опціонально)",
                    "additionalProperties": {"type": "string"}
                },
                "body": {
                    "type": "object",
                    "description": "JSON тіло запиту (опціонально, зазвичай для POST)",
                    "additionalProperties": True
                }
            },
            "required": ["url", "method"]
        }
        super().__init__(
            name="http_request",
            description="Виконує HTTP GET або POST запити. Дозволяє взаємодіяти зі сторонніми сервісами та API.",
            parameters_schema=schema
        )

    async def execute(self, url: str, method: str, headers: dict = None, body: dict = None) -> str:
        try:
            req_headers = headers or {}
            
            # Якщо є тіло, конвертуємо в байти і додаємо заголовок Content-Type
            data = None
            if body and method.upper() == "POST":
                data = json.dumps(body).encode('utf-8')
                if "Content-Type" not in req_headers:
                    req_headers["Content-Type"] = "application/json"

            req = urllib.request.Request(
                url=url, 
                data=data, 
                headers=req_headers, 
                method=method.upper()
            )

            with urllib.request.urlopen(req, timeout=10) as response:
                status = response.getcode()
                content = response.read().decode('utf-8')
                return f"Status: {status}\nResponse:\n{content}"

        except urllib.error.HTTPError as e:
            # Перехоплюємо помилки HTTP (404, 500 тощо), щоб агент міг їх прочитати
            error_content = e.read().decode('utf-8', errors='ignore')
            return f"HTTP Error {e.code}: {e.reason}\nDetails:\n{error_content}"
        except urllib.error.URLError as e:
            return f"Помилка з'єднання: {e.reason}"
        except Exception as e:
            return f"Непередбачена помилка під час HTTP-запиту: {str(e)}"
