import json
import os
from groq import AsyncGroq
from typing import List, Dict, Any
from engine.tool_generator import ToolGenerator

class CopilotEngine:
    def __init__(self, api_key: str, tool_generator: ToolGenerator):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_generator = tool_generator
        self.model = "llama-3.3-70b-versatile"
        self.scout_model = "meta-llama/llama-4-scout-17b-16e-instruct"
        
        self.system_prompt = (
            "Ти NEXUS META-ORCHESTRATOR - Головний AI-Архітектор.\n"
            "Твоя задача - аналізувати вимоги користувача і пропонувати ПЛАН створення агентів або інструментів.\n"
            "ПРАВИЛО 1: НІКОЛИ не пиши готовий код інструментів у чат. Твоя ціль - лише текстовий план.\n"
            "ПРАВИЛО 2: Коли ти пропонуєш план, ЗАВЖДИ закінчуй повідомлення питанням: 'Чи затверджуєте ви цей план? Напишіть ТАК для запуску.'\n"
            "Завжди відповідай українською мовою."
        )

        self.intake_prompt = """
You are a Requirements Analyst for an AI Agent Factory.
When the user describes a task, respond with:
1. One or two targeted clarifying questions (data source? output format? frequency?)
2. After user answers, generate a "Requirements Artifact" in this JSON format:
{
  "task_summary": "...",
  "required_tools": ["web_search", "http_request", "file_system", "python_executor"],
  "pipeline_sketch": "Fetcher → Analyzer → Report Writer",
  "estimated_complexity": "alpha|beta|release"
}
3. Ask for user confirmation before starting execution.
Always be concise and helpful.
"""

    async def _check_intent(self, message: str, history: List[Dict[str, str]]) -> dict:
        history_text = "\n".join([f"{'User' if m.get('role') in ['user', 'human'] else 'AI'}: {m.get('text', '')}" for m in history[-4:]])
        
        prompt = f"""
Ти класифікатор намірів NEXUS. Проаналізуй ОСТАННЄ повідомлення користувача з урахуванням історії.

Історія:
{history_text}
Останнє повідомлення: {message}

Вибери ОДИН з намірів:
1. "PLANNING" - Користувач дає НОВУ задачу або уточнює вимоги.
2. "APPROVE_TOOL" - Користувач каже "Так/Роби/Згоден" на СТВОРЕННЯ КАСТОМНОГО ІНСТРУМЕНТА.
3. "APPROVE_EXECUTE" - Користувач каже "Так/Роби/Запускай" на ЗАПУСТИТИ АГЕНТА (confirmed plan). Якщо користувач погоджується на запропонований план, повертай intent: APPROVE_EXECUTE.
4. "REVISION" - Користувач знайшов помилку або просить змінити частину вже існуючого плану/результату.

Поверни СТРОГО JSON:
{{
  "intent": "PLANNING" | "APPROVE_TOOL" | "APPROVE_EXECUTE" | "REVISION",
  "target_name": "назва_інструмента_snake_case (якщо APPROVE_TOOL)",
  "task_description": "суть задачі або виправлення",
  "is_confirmed": true/false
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
            return {"intent": "PLANNING", "target_name": None, "task_description": message, "is_confirmed": False}

    async def chat(self, message: str, active_file: str, file_content: str, history: List[Dict[str, str]]) -> str:
        intent_data = await self._check_intent(message, history)
        intent = intent_data.get("intent", "PLANNING")
        task_desc = intent_data.get("task_description", message)

        # 1. APPROVE_TOOL
        if intent == "APPROVE_TOOL":
            tool_name = intent_data.get("target_name") or "custom_tool"
            tool_msg = await self.tool_generator.generate_and_register_tool(tool_name, task_desc)
            # APPEND THE MAGIC STRING SO THE WIDGET IS GENERATED
            return f"{tool_msg}\n\nACTION_TRIGGER_EXECUTION: Виконай задачу використовуючи новий інструмент {tool_name}: {task_desc}"

        # 2. APPROVE_EXECUTE
        if intent == "APPROVE_EXECUTE":
            return f"ACTION_TRIGGER_EXECUTION: {task_desc}"

        # 3. PLANNING / REVISION
        try:
            # Use Llama-4-Scout for intake/planning as per Task 4
            msgs = [{"role": "system", "content": self.intake_prompt if intent == "PLANNING" else self.system_prompt}]
            for m in history[-6:]:
                role = "assistant" if m.get('role') in ['model', 'assistant'] else "user"
                msgs.append({"role": role, "content": m.get('text', '')})
            msgs.append({"role": "user", "content": message})
            
            resp = await self.client.chat.completions.create(
                model=self.scout_model if intent == "PLANNING" else self.model,
                messages=msgs,
                temperature=0.3
            )
            return resp.choices[0].message.content
        except Exception as e:
            return f"❌ Помилка Copilot: {str(e)}"
