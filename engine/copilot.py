import json
from groq import AsyncGroq
from typing import List, Dict, Any
from engine.tool_generator import ToolGenerator

class CopilotEngine:
    """
    NEXUS META-ORCHESTRATOR. 
    Агент-архітектор, що планує задачі з користувачем та запускає виконання.
    """
    def __init__(self, api_key: str, tool_generator: ToolGenerator):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_generator = tool_generator
        self.model = "llama-3.3-70b-versatile"
        self.system_prompt = (
            "Ти NEXUS META-ORCHESTRATOR - Головний AI-Архітектор платформи.\n"
            "Твоя задача - планувати вирішення задач. Обговорюй план з користувачем.\n"
            "НЕ генеруй код чи YAML відразу. Отримай згоду на план.\n"
            "Коли користувач каже 'роби', 'запускай' або погоджується - переходимо до виконання.\n"
            "Завжди відповідай українською мовою."
        )

    async def _check_intent(self, message: str, history: List[Dict[str, str]]) -> dict:
        """Класифікація наміру з урахуванням історії."""
        history_text = ""
        for msg in history[-6:]:
            role = "Користувач" if msg.get("role") in ["user", "human"] else "Асистент"
            text = msg.get("text") or msg.get("content", "")
            history_text += f"{role}: {text}\n"

        prompt = f"""
Проаналізуй ОСТАННЄ повідомлення користувача в контексті попереднього діалогу.
Який головний намір поточного повідомлення?

Вибери один з 3 варіантів:
1. "PLANNING" - Користувач просто спілкується, ставить питання або ми обговорюємо план дій (БЕЗ команди на виконання чи створення коду).
2. "CREATE_TOOL" - Користувач ЯВНО просить написати/створити новий інструмент (скіл, функцію) на Python.
3. "EXECUTE_TASK" - Користувач дає згоду на план і каже ПРЯМО ЗАРАЗ запустити виконання (наприклад: "Так, запускай", "Роби", "Go", "Починай").

Поверни JSON:
{{
  "intent": "PLANNING" | "CREATE_TOOL" | "EXECUTE_TASK",
  "tool_name": "назва_інструмента_англійською_з_нижнім_підкресленням",
  "task_description": "детальний опис задачі для генератора"
}}

Історія діалогу:
{history_text}

ОСТАННЄ Повідомлення користувача: {message}
"""
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content.strip())
            # Гарантуємо наявність полів
            data["tool_name"] = str(data.get("tool_name") or "custom_tool")
            data["task_description"] = str(data.get("task_description") or message)
            return data
        except:
            return {"intent": "PLANNING", "tool_name": "custom_tool", "task_description": message}

    async def chat(self, message: str, active_file: str, file_content: str, history: List[Dict[str, str]]) -> str:
        intent_data = await self._check_intent(message, history)
        intent = intent_data.get("intent", "PLANNING")
        
        # 1. Запит на створення інструмента
        if intent == "CREATE_TOOL":
            tool_name = intent_data["tool_name"]
            desc = intent_data["task_description"]
            res = await self.tool_generator.generate_and_register_tool(tool_name, desc)
            return f"🛠️ **Автономна інженерія:**\n\n{res}"

        # 2. Запит на виконання задачі (Сигнал для main.py)
        if intent == "EXECUTE_TASK":
            return f"ACTION_TRIGGER_EXECUTION: {intent_data['task_description']}"

        # 3. Звичайне планування/чат
        try:
            msgs = [{"role": "system", "content": self.system_prompt}]
            if active_file: msgs.append({"role": "system", "content": f"Файл: {active_file}\n{file_content}"})
            for m in history: msgs.append({"role": "assistant" if m.get("role") in ["model", "assistant"] else "user", "content": m.get("text") or m.get("content", "")})
            msgs.append({"role": "user", "content": message})
            
            resp = await self.client.chat.completions.create(model=self.model, messages=msgs, temperature=0.3)
            return resp.choices[0].message.content
        except Exception as e:
            return f"Помилка Copilot: {str(e)}"
