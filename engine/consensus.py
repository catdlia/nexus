import asyncio
from groq import AsyncGroq

class ConsensusEngine:
    """
    Рушій Консиліуму (Triangulation Engine).
    Захищає від галюцинацій шляхом паралельного опитування кількох моделей та синтезу найкращої відповіді Суддею.
    """
    def __init__(self, api_key: str):
        self.client = AsyncGroq(api_key=api_key)
        self.expert_models = [
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768"
        ]
        self.judge_model = "llama-3.3-70b-versatile"

    async def _ask_expert(self, model: str, task_prompt: str) -> str:
        """Опитує конкретного експерта."""
        try:
            response = await self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "Ти експерт. Виріши задачу максимально точно."},
                    {"role": "user", "content": task_prompt}
                ],
                temperature=0.4
            )
            return f"--- Відповідь від {model} ---\n{response.choices[0].message.content}"
        except Exception as e:
            return f"--- Відповідь від {model} (Помилка) ---\n{str(e)}"

    async def get_consensus(self, task_prompt: str) -> str:
        """
        Робить паралельно 3 запити, отримує різні варіанти,
        потім Суддя синтезує єдиний ідеальний результат.
        """
        print(f"⚖️ Запуск Консиліуму для задачі: {task_prompt[:50]}...")
        
        # 1. Паралельне опитування експертів
        tasks = [self._ask_expert(model, task_prompt) for model in self.expert_models]
        expert_responses = await asyncio.gather(*tasks)
        combined_responses = "\n\n".join(expert_responses)

        # 2. Синтез Суддею
        judge_prompt = f"""
Ось 3 варіанти вирішення задачі від різних експертів. 
Проаналізуй їх, знайди помилки, об'єднай найкращі ідеї і видай один ідеальний фінальний результат.

Задача: {task_prompt}

Варіанти:
{combined_responses}
"""
        try:
            response = await self.client.chat.completions.create(
                model=self.judge_model,
                messages=[
                    {"role": "system", "content": "Ти Верховний Суддя. Твоя задача - знайти істину та синтезувати ідеальну відповідь на основі думок експертів."},
                    {"role": "user", "content": judge_prompt}
                ],
                temperature=0.2
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"❌ Помилка синтезу Суддею: {str(e)}"
