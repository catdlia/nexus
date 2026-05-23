import json
from groq import AsyncGroq
from typing import List, Dict, Any
from engine.tool_generator import ToolGenerator

class CopilotEngine:
    """
    Розумний AI-асистент для панелі IDE.
    Працює як маршрутизатор: може підказувати код, або автоматично 
    делегувати запит до ToolGenerator для створення нових інструментів.
    """
    def __init__(self, api_key: str, tool_generator: ToolGenerator):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_generator = tool_generator
        self.model = "llama-3.3-70b-versatile"
        self.system_prompt = (
            "Ти NEXUS COPILOT - AI-асистент всередині IDE для створення мультиагентних графів. "
            "Допомагай користувачу писати Python код та конфігурувати YAML пайплайни. "
            "Завжди відповідай українською мовою. Будь лаконічним і технічно точним."
        )

    async def _check_intent(self, message: str) -> dict:
        """
        Прихований виклик LLM для класифікації наміру користувача.
        Визначає, чи хоче користувач створити новий інструмент.
        """
        intent_prompt = f"""
Чи просить користувач створити новий інструмент (скіл, функцію)? 
Відповідай строго у форматі JSON без жодних додаткових слів:
{{"is_tool_request": true/false, "tool_name": "вгадай_назву_на_англійській_з_нижнім_підкресленням", "task_description": "опис того що треба зробити"}}

Повідомлення користувача: {message}
"""
        try:
            response = await self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": intent_prompt}],
                temperature=0.0,
                response_format={"type": "json_object"} # Гарантує валідний JSON від Groq
            )
            
            content = response.choices[0].message.content.strip()
            return json.loads(content)
        except Exception as e:
            print(f"⚠️ Помилка аналізу наміру Copilot: {e}")
            return {"is_tool_request": False}

    async def chat(self, message: str, active_file: str, file_content: str, history: List[Dict[str, str]]) -> str:
        """
        Обробляє повідомлення користувача.
        """
        # 1. Прихована перевірка наміру
        intent_data = await self._check_intent(message)
        
        # 2. Якщо користувач просить створити інструмент -> Делегуємо генератору
        if intent_data.get("is_tool_request"):
            tool_name = intent_data.get("tool_name", "custom_tool")
            task_description = intent_data.get("task_description", message)
            
            print(f"🛠️ Copilot розпізнав запит на створення інструмента: {tool_name}")
            
            # Викликаємо генератор
            result = await self.tool_generator.generate_and_register_tool(tool_name, task_description)
            return f"🛠️ **Створення інструмента:** `{tool_name}`\n\n{result}"
        
        # 3. Якщо це звичайне питання -> Працюємо як чат
        try:
            messages = [{"role": "system", "content": self.system_prompt}]
            
            if active_file:
                context = f"Поточний відкритий файл: {active_file}\nВміст файлу:\n```\n{file_content}\n```"
                messages.append({"role": "system", "content": context})
            
            for msg in history:
                role = "assistant" if msg.get("role") == "model" else msg.get("role", "user")
                text = msg.get("text") or msg.get("content", "")
                messages.append({"role": role, "content": text})
                
            messages.append({"role": "user", "content": message})
            
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"❌ Помилка Copilot: {str(e)}"
