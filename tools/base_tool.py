from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseTool(ABC):
    """
    Абстрактний базовий клас для всіх інструментів агента.
    """
    def __init__(self, name: str, description: str, parameters_schema: Dict[str, Any]):
        self.name = name
        self.description = description
        self.parameters_schema = parameters_schema

    @abstractmethod
    async def execute(self, **kwargs) -> Any:
        """
        Метод для виконання основної логіки інструменту.
        """
        pass

    def to_openai_tool(self) -> Dict[str, Any]:
        """
        Повертає опис інструменту у форматі OpenAI (для Groq).
        """
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters_schema
            }
        }
