import os
import importlib.util
import sys
import json
from groq import AsyncGroq
from vector_db.tool_registry import ToolRegistry
from tools.base_tool import BaseTool
from typing import Any

class ToolGenerator:
    """
    Генератор нових скілів (інструментів) на льоту.
    Використовує LLM для написання коду та динамічно реєструє його в системі.
    """
    def __init__(self, api_key: str, tool_registry: ToolRegistry):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_registry = tool_registry
        self.custom_tools_dir = os.path.abspath("./workspace/custom_tools")
        
        if not os.path.exists(self.custom_tools_dir):
            os.makedirs(self.custom_tools_dir)
            # Додаємо в sys.path для коректного імпорту
            if self.custom_tools_dir not in sys.path:
                sys.path.append(self.custom_tools_dir)

    async def generate_and_register_tool(self, tool_name: str, task_description: str) -> str:
        """
        Генерує код інструмента через LLM, зберігає його та реєструє в реєстрі.
        """
        print(f"🤖 Генерація нового інструмента: {tool_name} для задачі: {task_description}")
        
        prompt = f"""
Напиши Python-код для нового інструменту (наслідує BaseTool з tools.base_tool). 
Інструмент має називатись {tool_name} і вирішувати задачу: {task_description}.

ВИМОГИ:
1. Використовуй строго: from tools.base_tool import BaseTool
2. Реалізуй async def execute(self, **kwargs).
3. Поверни ТІЛЬКИ чистий Python-код. Жодних пояснень, жодних ```python та markdown-тегів.
4. Весь код має бути в одному файлі.
5. Клас має називатись {tool_name} (з великої літери, CamelCase).
"""
        try:
            # 1. Запит до LLM
            response = await self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            
            code = response.choices[0].message.content.strip()
            # Очищення від можливих markdown тегів (якщо LLM їх все ж додала)
            code = code.replace("```python", "").replace("```", "").strip()

            # 2. Збереження у файл
            file_path = os.path.join(self.custom_tools_dir, f"{tool_name.lower()}.py")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(code)
            
            print(f"💾 Код збережено у {file_path}")

            # 3. Динамічне завантаження модуля
            spec = importlib.util.spec_from_file_location(tool_name, file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            # 4. Пошук класу та реєстрація
            # Шукаємо клас, який є підкласом BaseTool (але не сам BaseTool)
            tool_class = None
            for attr_name in dir(module):
                attr = getattr(module, attr_name)
                if (isinstance(attr, type) and 
                    issubclass(attr, BaseTool) and 
                    attr is not BaseTool):
                    tool_class = attr
                    break
            
            if not tool_class:
                return f"❌ Помилка: У згенерованому коді не знайдено класу, що наслідує BaseTool."

            # Створюємо інстанс та реєструємо
            tool_instance = tool_class()
            self.tool_registry.register_tool(tool_instance)
            
            return f"✅ Інструмент {tool_name} успішно згенеровано, завантажено та зареєстровано!"

        except Exception as e:
            error_msg = f"❌ Критична помилка генерації інструмента {tool_name}: {str(e)}"
            print(error_msg)
            return error_msg
