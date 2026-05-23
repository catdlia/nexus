import json
from groq import AsyncGroq
from typing import List, Dict
from engine.tool_generator import ToolGenerator

class CopilotEngine:
    def __init__(self, api_key: str, tool_generator: ToolGenerator):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_generator = tool_generator
        self.model = "llama-3.3-70b-versatile"
        
        self.system_prompt = (
            "Ти NEXUS META-ORCHESTRATOR - Головний AI-Архітектор.\n"
            "Твоя задача - аналізувати вимоги користувача і пропонувати ПЛАН створення агентів або інструментів.\n"
            "ПРАВИЛО 1: НІКОЛИ не пиши готовий код інструментів у чат. Твоя ціль - лише текстовий план.\n"
            "ПРАВИЛО 2: Коли ти пропонуєш план, ЗАВЖДИ закінчуй повідомлення питанням: 'Чи затверджуєте ви цей план? Напишіть ТАК для запуску.'\n"
            "Завжди відповідай українською мовою."
        )

    async def _check_intent(self, message: str, history: List[Dict[str, str]]) -> dict:
        history_text = "\n".join([f"{'User' if m.get('role') in ['user', 'human'] else 'AI'}: {m.get('text', '')}" for m in history[-4:]])
        
        prompt = f"""
Ти класифікатор намірів. Проаналізуй ОСТАННЄ повідомлення користувача з урахуванням історії.
Історія:
{history_text}
Останнє повідомлення: {message}

Вибери ОДИН з 3 намірів:
1. "PLANNING" - Користувач дає НОВУ задачу, питає щось, АБО просить змінити попередній план. (Згоди на запуск ще НЕМАЄ).
2. "APPROVE_TOOL" - Користувач каже "Так/Роби/Згоден" на твою попередню пропозицію СТВОРИТИ КАСТОМНИЙ ІНСТРУМЕНТ (Python код).
3. "APPROVE_EXECUTE" - Користувач каже "Так/Роби/Запускай" на твою попередню пропозицію ЗАПУСТИТИ АГЕНТА В РОБОТУ (виконання задачі).

Поверни СТРОГО JSON:
{{
  "intent": "PLANNING" | "APPROVE_TOOL" | "APPROVE_EXECUTE",
  "target_name": "назва_інструмента_snake_case (тільки якщо APPROVE_TOOL, інакше null)",
  "task_description": "детальна суть задачі (про що домовились)"
}}
"""
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            raw_text = response.choices[0].message.content.strip()
            return json.loads(raw_text)
        except Exception as e:
            print(f"Intent Parse Error: {e}")
            return {"intent": "PLANNING", "target_name": None, "task_description": message}

    async def chat(self, message: str, active_file: str, file_content: str, history: List[Dict[str, str]]) -> str:
        intent_data = await self._check_intent(message, history)
        intent = intent_data.get("intent", "PLANNING")
        task_desc = intent_data.get("task_description", message)

        # 1. Юзер погодився на створення інструмента
        if intent == "APPROVE_TOOL":
            tool_name = intent_data.get("target_name") or "custom_tool"
            return await self.tool_generator.generate_and_register_tool(tool_name, task_desc)

        # 2. Юзер погодився на запуск воркера
        if intent == "APPROVE_EXECUTE":
            return f"ACTION_TRIGGER_EXECUTION: {task_desc}"

        # 3. Режим обговорення (PLANNING) - Формуємо план
        try:
            msgs = [{"role": "system", "content": self.system_prompt}]
            for m in history[-6:]:
                role = "assistant" if m.get("role") in ["model", "assistant"] else "user"
                msgs.append({"role": role, "content": m.get("text", "")})
            msgs.append({"role": "user", "content": message})
            
            resp = await self.client.chat.completions.create(
                model=self.model,
                messages=msgs,
                temperature=0.3
            )
            return resp.choices[0].message.content
        except Exception as e:
            return f"❌ Помилка Copilot: {str(e)}"
