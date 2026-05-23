import os
from tools.base_tool import BaseTool
from typing import Any, Dict

class FileSystemTool(BaseTool):
    """
    Інструмент для безпечної роботи з файловою системою в межах директорії ./workspace.
    """
    def __init__(self):
        self.base_path = os.path.abspath("./workspace")
        if not os.path.exists(self.base_path):
            os.makedirs(self.base_path)
            
        schema = {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string", 
                    "enum": ["read", "write", "list"],
                    "description": "Дія: прочитати, записати або переглянути список файлів"
                },
                "filename": {"type": "string", "description": "Ім'я файлу (для read/write)"},
                "content": {"type": "string", "description": "Вміст файлу (лише для write)"}
            },
            "required": ["action"]
        }
        super().__init__(
            name="file_system",
            description="Дозволяє читати, записувати та переглядати файли в папці ./workspace",
            parameters_schema=schema
        )

    def _get_safe_path(self, filename: str) -> str:
        safe_path = os.path.abspath(os.path.join(self.base_path, filename))
        if not safe_path.startswith(self.base_path):
            raise PermissionError("Спроба доступу за межі робочої директорії!")
        return safe_path

    async def execute(self, action: str, filename: str = None, content: str = None) -> str:
        try:
            if action == "list":
                files = os.listdir(self.base_path)
                return f"Файли в директорії: {', '.join(files) if files else 'пусто'}"
            
            if not filename:
                return "Помилка: Потрібно вказати ім'я файлу."
                
            path = self._get_safe_path(filename)
            
            if action == "read":
                if not os.path.exists(path):
                    return f"Помилка: Файл {filename} не існує."
                with open(path, 'r', encoding='utf-8') as f:
                    return f.read()
                    
            if action == "write":
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(content or "")
                return f"Файл {filename} успішно записано."
                
            return "Невідома дія."
        except Exception as e:
            return f"Помилка файлової системи: {str(e)}"
