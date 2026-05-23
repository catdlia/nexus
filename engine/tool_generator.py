import os
import importlib.util
import sys
import json
import traceback
from groq import AsyncGroq
from vector_db.tool_registry import ToolRegistry
from tools.base_tool import BaseTool
from typing import Any, List, Dict

class ToolGenerator:
    """
    Агентний генератор інструментів.
    Підтримує ітеративне виправлення помилок (Self-Correction), якщо згенерований код не працює.
    """
    def __init__(self, api_key: str, tool_registry: ToolRegistry):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_registry = tool_registry
        self.custom_tools_dir = os.path.abspath("./workspace/custom_tools")
        self.model = "llama-3.3-70b-versatile"
        
        if not os.path.exists(self.custom_tools_dir):
            os.makedirs(self.custom_tools_dir)
        if self.custom_tools_dir not in sys.path:
            sys.path.append(self.custom_tools_dir)

    async def generate_and_register_tool(self, tool_name: str, task_description: str, max_retries: int = 3) -> str:
        """
        Генерує інструмент, намагаючись автоматично виправити помилки в коді до 3 разів.
        """
        # Жорстка перевірка на назву (захист від NoneType)
        tool_name = (tool_name or "custom_tool").lower()
        
        print(f"🤖 [Генератор] Починаю створення інструмента: {tool_name}")
        
        system_prompt = f"""
Ти Senior Python Developer. Напиши код для інструменту, що наслідує BaseTool.
Інструмент: {tool_name}
Задача: {task_description}

ПРИКЛАД ПРАВИЛЬНОЇ ІНІЦІАЛІЗАЦІЇ:
```python
from tools.base_tool import BaseTool

class MyTool(BaseTool):
    def __init__(self):
        schema = {{
            "type": "object",
            "properties": {{
                "param": {{"type": "string", "description": "опис"}}
            }},
            "required": ["param"]
        }}
        super().__init__(
            name="{tool_name}", 
            description="Чіткий опис інструменту", 
            parameters_schema=schema
        )

    async def execute(self, **kwargs):
        return "результат"
```

СУВОРІ ПРАВИЛА:
1. Використовуй ТІЛЬКИ вбудовані бібліотеки Python (urllib.request, json, re, os).
2. КАТЕГОРИЧНО ЗАБОРОНЕНО сторонні ліби (requests, pandas тощо).
3. Поверни ТІЛЬКИ чистий код без пояснень.
"""
        messages = [{"role": "system", "content": system_prompt}]
        last_generated_code = ""

        for attempt in range(max_retries):
            try:
                response = await self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    temperature=0.1
                )
                
                code = response.choices[0].message.content.strip()
                code = code.replace("```python", "").replace("```", "").strip()
                last_generated_code = code

                file_name = f"{tool_name}_v{attempt}.py"
                file_path = os.path.join(self.custom_tools_dir, file_name)
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(code)

                module_name = f"dynamic_tool_{tool_name}_{attempt}"
                spec = importlib.util.spec_from_file_location(module_name, file_path)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                tool_class = None
                for attr_name in dir(module):
                    attr = getattr(module, attr_name)
                    if (isinstance(attr, type) and issubclass(attr, BaseTool) and attr is not BaseTool):
                        tool_class = attr
                        break
                
                if not tool_class:
                    raise ImportError("Клас не знайдено.")

                tool_instance = tool_class()
                self.tool_registry.register_tool(tool_instance)
                print(f"✅ [Генератор] Інструмент {tool_name} успішно створено (Спроба {attempt+1})")
                return f"Успішно зареєстровано інструмент {tool_name}."

            except Exception as e:
                error_detail = str(e)
                print(f"⚠️ [Генератор] Спроба {attempt+1} невдала: {error_detail}")
                messages.append({"role": "assistant", "content": last_generated_code})
                messages.append({"role": "user", "content": f"Виправ помилку: {error_detail}. Надішли весь код знову."})
                
                if attempt == max_retries - 1:
                    return f"❌ Помилка: {error_detail}"

        return "❌ Невідома помилка."
