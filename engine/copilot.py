import json
from groq import AsyncGroq
from typing import List, Dict, Any
from engine.tool_generator import ToolGenerator

class CopilotEngine:
    """
    NEXUS META-ORCHESTRATOR. 
    Агент-архітектор, що планує задачі з користувачем та запускає виконання.
    НЕ генерує статичні графи. Всі кроки агент виконує динамічно.
    """
    def __init__(self, api_key: str, tool_generator: ToolGenerator):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_generator = tool_generator
        self.model = "llama-3.3-70b-versatile"
        self.system_prompt = (
            "Ти NEXUS META-ORCHESTRATOR - Головний AI-Архітектор платформи.\n"
            "Твоя задача - обговорювати з користувачем план вирішення задач.\n"
            "Коли план затверджено і користувач дає команду ('роби', 'запускай', 'згоден') - "
            "ми запускаємо автономного агента, який сам побудує граф дій у реальному часі.\n"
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
Проаналізуй ОСТАННЄ повідомлення користувача в контексті діалогу.
Вибери ОДИН з 3 намірів:
1. "PLANNING" - Звичайний чат, обговорення ідей, уточнення.
2. "CREATE_TOOL" - Користувач ЯВНО просить написати Python-код для нового кастомного інструменту/скіла.
3. "EXECUTE_TASK" - Користувач каже "Запускай", "Починай", "Роби", "Так" (дає команду на автономне виконання).

Поверни СТРОГО JSON без markdown тегів:
{{
  "intent": "PLANNING" | "CREATE_TOOL" | "EXECUTE_TASK",
  "tool_name": "назва_інструмента_якщо_CREATE_TOOL (snake_case) або 'custom_tool'",
  "task_description": "детальний опис задачі для виконання або генерації"
}}

Історія діалогу:
{history_text}

Останнє повідомлення: {message}
"""
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content.strip())
            data["tool_name"] = str(data.get("tool_name") or "custom_tool")
            data["task_description"] = str(data.get("task_description") or message)
            return data
        except Exception as e:
            print(f"⚠️ Помилка класифікації: {e}")
            return {"intent": "PLANNING", "tool_name": "custom_tool", "task_description": message}

    async def chat(self, message: str, active_file: str, file_content: str, history: List[Dict[str, str]]) -> str:
        intent_data = await self._check_intent(message, history)
        intent = intent_data.get("intent", "PLANNING")
        task_desc = intent_data["task_description"]

        if intent == "CREATE_TOOL":
            tool_name = intent_data["tool_name"]
            print(f"🛠️ [Copilot] Запуск генерації інструмента: {tool_name}")
            result = await self.tool_generator.generate_and_register_tool(tool_name, task_desc)
            return f"✅ Інструмент згенеровано: \n\n {result}"

        if intent == "EXECUTE_TASK":
            return f"ACTION_TRIGGER_EXECUTION: {task_desc}"

        try:
            msgs = [{"role": "system", "content": self.system_prompt}]
            if active_file:
                msgs.append({"role": "system", "content": f"Файл: {active_file}\nContent:\n{file_content}"})
            
            for m in history:
                role = "assistant" if m.get("role") in ["model", "assistant"] else "user"
                msgs.append({"role": role, "content": m.get("text") or m.get("content", "")})
                
            msgs.append({"role": "user", "content": message})
            
            resp = await self.client.chat.completions.create(
                model=self.model,
                messages=msgs,
                temperature=0.3
            )
            return resp.choices[0].message.content
        except Exception as e:
            return f"❌ Помилка Copilot: {str(e)}"
