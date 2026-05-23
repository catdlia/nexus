import json
from groq import AsyncGroq
from typing import List, Dict, Any
from engine.tool_generator import ToolGenerator

class CopilotEngine:
    """
    Розумний AI-асистент для панелі IDE (Meta-Orchestrator).
    Працює як архітектор: спочатку обговорює план, і лише після згоди користувача
    делегує створення інструменту до ToolGenerator.
    """
    def __init__(self, api_key: str, tool_generator: ToolGenerator):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_generator = tool_generator
        self.model = "llama-3.3-70b-versatile"
        self.system_prompt = (
            "Ти NEXUS META-ORCHESTRATOR - Головний AI-Архітектор платформи. Твоя задача - створювати інших агентів та інструменти.\n"
            "ПРАВИЛО 1: НІКОЛИ не генеруй код відразу. Спочатку розпиши детальний ПЛАН (які бібліотеки, які аргументи).\n"
            "ПРАВИЛО 2: В кінці плану ЗАВЖДИ питай: 'Чи затверджуєте ви цей план? Напишіть ТАК для генерації'.\n"
            "Завжди відповідай українською мовою."
        )

    async def _check_intent(self, message: str, history: List[Dict[str, str]]) -> dict:
        """
        Аналізує історію та поточне повідомлення для класифікації наміру користувача.
        """
        # Формуємо короткий контекст історії (останні 6 повідомлень для економії токенів)
        history_text = ""
        recent_history = history[-6:] if len(history) > 6 else history
        for msg in recent_history:
            role = "Користувач" if msg.get("role") in ["user", "human"] else "Асистент"
            text = msg.get("text") or msg.get("content", "")
            history_text += f"{role}: {text}\n"

        intent_prompt = f"""
Проаналізуй останнє повідомлення користувача ТА історію діалогу.
Вибери один з 3 намірів:
1. "PLANNING" - Користувач просить створити інструмент/агента, АБО вносить правки в запропонований план. (Код генерувати ще РАНО).
2. "GENERATION" - Користувач ДАВ ЗГОДУ на план (написав "Так", "Генеруй", "Підходить", "Роби").
3. "CHAT" - Звичайна розмова, питання по коду, привітання.

Поверни СТРОГО валідний JSON без markdown тегів:
{{
  "intent": "PLANNING" | "GENERATION" | "CHAT",
  "tool_name": "назва_інструмента_з_нижнім_підкресленням (тільки якщо GENERATION)",
  "task_description": "детальний опис для ToolGenerator (тільки якщо GENERATION)"
}}

Історія діалогу:
{history_text}

Останнє повідомлення користувача: {message}
"""
        try:
            response = await self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": intent_prompt}],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            
            content = response.choices[0].message.content.strip()
            # Очищення від маркдауну, якщо він раптом з'явився
            content = content.replace("```json", "").replace("```", "").strip()
            
            return json.loads(content)
        except Exception as e:
            print(f"⚠️ Помилка класифікації намірів у Copilot: {e}")
            # Фолбек на звичайний чат у разі помилки
            return {"intent": "CHAT"}

    async def chat(self, message: str, active_file: str, file_content: str, history: List[Dict[str, str]]) -> str:
        """
        Обробляє повідомлення користувача з урахуванням розпізнаного наміру (Intent).
        """
        print(f"🧠 [Copilot] Аналіз наміру для повідомлення...")
        intent_data = await self._check_intent(message, history)
        intent = intent_data.get("intent", "CHAT")
        print(f"🎯 [Copilot] Розпізнано намір: {intent}")

        # ГІЛКА 1: Користувач дав згоду на план, запускаємо генерацію коду
        if intent == "GENERATION":
            tool_name = intent_data.get("tool_name", "custom_tool")
            task_description = intent_data.get("task_description", "Реалізація плану з діалогу")
            
            print(f"🛠️ [Copilot] Затверджено. Передаю задачу до ToolGenerator: {tool_name}")
            
            # Виклик автономного генератора інструментів
            result = await self.tool_generator.generate_and_register_tool(tool_name, task_description)
            
            return f"✅ Інструмент `{tool_name}` успішно згенеровано за вашим планом!\n\n{result}\n\nТепер ви можете перетягнути ноду на полотно і протестувати його."

        # ГІЛКА 2: Звичайний чат або обговорення плану (PLANNING / CHAT)
        try:
            messages = [{"role": "system", "content": self.system_prompt}]
            
            # Додаємо контекст відкритого файлу, якщо він існує
            if active_file:
                context = f"Поточний відкритий файл: {active_file}\nВміст файлу:\n```\n{file_content}\n```"
                messages.append({"role": "system", "content": context})
            
            # Додаємо історію чату (конвертація у формат OpenAI)
            for msg in history:
                role = "assistant" if msg.get("role") in ["model", "assistant"] else "user"
                text = msg.get("text") or msg.get("content", "")
                messages.append({"role": role, "content": text})
                
            # Додаємо поточне повідомлення
            messages.append({"role": "user", "content": message})
            
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            error_msg = f"❌ Помилка в Copilot (чат-рушій): {str(e)}"
            print(error_msg)
            return error_msg
