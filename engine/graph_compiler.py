import asyncio
import json
import yaml
from typing import List, Dict, Any
from groq import AsyncGroq
from vector_db.tool_registry import ToolRegistry

class GraphCompiler:
    """
    Генератор Графа виконання (Graph Compiler). 
    Реалізує концепцію 'Зоопарк моделей' для синтезу оптимального плану.
    """
    def __init__(self, api_key: str, tool_registry: ToolRegistry):
        self.client = AsyncGroq(api_key=api_key)
        self.tool_registry = tool_registry
        # Моделі для зоопарку
        self.zoo_models = [
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768"
        ]
        self.orchestrator_model = "llama-3.3-70b-versatile"

    async def _get_model_plan(self, model: str, user_prompt: str) -> str:
        """Отримує покроковий план від конкретної моделі."""
        try:
            response = await self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "Ти архітектор ШІ-систем. Запропонуй покроковий план вирішення задачі."},
                    {"role": "user", "content": f"Задача: {user_prompt}"}
                ],
                max_tokens=1000
            )
            return f"--- План від {model} ---\n{response.choices[0].message.content}"
        except Exception as e:
            return f"Помилка моделі {model}: {str(e)}"

    async def compile_graph(self, user_prompt: str) -> str:
        """
        Головний метод: Зоопарк -> Синтез -> YAML
        """
        print(f"🏗️ Починаю компіляцію графа для: {user_prompt[:50]}...")

        # Крок 1: Паралельний запуск Зоопарку моделей
        tasks = [self._get_model_plan(model, user_prompt) for model in self.zoo_models]
        plans = await asyncio.gather(*tasks)
        combined_plans = "\n\n".join(plans)

        # Крок 2: Пошук інструментів у реєстрі
        relevant_tools = self.tool_registry.find_tools_for_task(user_prompt)
        tools_description = "\n".join([f"- {t['name']}: {t['description']}" for t in relevant_tools])

        # Крок 3: Синтез фінального YAML Головним Оркестратором
        synthesis_prompt = f"""
Проаналізуй 3 плани від різних моделей та доступні інструменти. 
Створи оптимальний граф виконання у форматі YAML.

Доступні інструменти:
{tools_description}

Плани моделей:
{combined_plans}

ВИМОГИ ДО YAML:
1. Використовуй строго вузли типів: MAIN, SUMMARY, ACTION_EXECUTOR, CRITIC.
2. Кожен вузол має містити: id, type, instruction, tools (список назв).
3. Структура:
   name: pipeline_name
   nodes:
     - id: node_1
       type: ACTION_EXECUTOR
       instruction: "що зробити"
       tools: ["назва_інструменту"]
   edges:
     - source: node_1
       target: node_2

Поверни ТІЛЬКИ чистий YAML.
"""
        try:
            response = await self.client.chat.completions.create(
                model=self.orchestrator_model,
                messages=[
                    {"role": "system", "content": "Ти Головний Оркестратор. Твоя єдина задача - генерувати валідний YAML граф."},
                    {"role": "user", "content": synthesis_prompt}
                ],
                temperature=0.1
            )
            yaml_content = response.choices[0].message.content
            # Очищення від markdown-тегів, якщо вони є
            yaml_content = yaml_content.replace("```yaml", "").replace("```", "").strip()
            return yaml_content
        except Exception as e:
            return f"Error during synthesis: {str(e)}"
