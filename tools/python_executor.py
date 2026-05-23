import subprocess
import sys
from tools.base_tool import BaseTool
from typing import Any

class PythonExecutorTool(BaseTool):
    """
    Інструмент для виконання коду Python у фоновому процесі.
    """
    def __init__(self):
        schema = {
            "type": "object",
            "properties": {
                "code": {
                    "type": "string",
                    "description": "Повний код Python для виконання"
                }
            },
            "required": ["code"]
        }
        super().__init__(
            name="python_executor",
            description="Виконує код Python та повертає STDOUT/STDERR. Має таймаут 10 секунд.",
            parameters_schema=schema
        )

    async def execute(self, code: str) -> str:
        try:
            # Виконання коду через subprocess для ізоляції
            process = subprocess.Popen(
                [sys.executable, "-c", code],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            try:
                stdout, stderr = process.communicate(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                return "Помилка: Перевищено таймаут виконання (10 секунд)."
                
            result = ""
            if stdout:
                result += f"STDOUT:\n{stdout}\n"
            if stderr:
                result += f"STDERR:\n{stderr}"
                
            return result or "Код виконано успішно (вихід порожній)."
            
        except Exception as e:
            return f"Критична помилка виконання: {str(e)}"
