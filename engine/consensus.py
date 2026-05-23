import asyncio
from groq import AsyncGroq
import os

MODELS_ZOO = [
    "meta-llama/llama-4-scout-17b-16e-instruct",
    "llama-3.3-70b-versatile",
    "qwen/qwen3-32b",
    "openai/gpt-oss-120b",
]
JUDGE_MODEL = "llama-3.1-8b-instant"

async def triangulate(task: str, context: str) -> str:
    """Run task through model zoo in parallel, synthesize with judge."""
    # Assuming API key is set in environment, or we use a global client.
    # To keep it robust, we'll instantiate standard AsyncGroq which picks up GROQ_API_KEY.
    client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))
    
    async def query_model(model: str) -> str:
        try:
            resp = await client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are an expert AI architect. Be concise."},
                    {"role": "user", "content": f"Context: {context}\n\nTask: {task}"}
                ],
                max_tokens=1000
            )
            return f"[{model}]: {resp.choices[0].message.content}"
        except Exception as e:
            return f"[{model}]: Error - {str(e)}"
    
    # TRUE PARALLEL execution
    responses = await asyncio.gather(*[query_model(m) for m in MODELS_ZOO])
    
    # Judge synthesizes
    combined = "\n\n".join(responses)
    try:
        judge_resp = await client.chat.completions.create(
            model=JUDGE_MODEL,
            messages=[{
                "role": "user",
                "content": f"You are a judge. Synthesize these expert opinions into one best answer.\n\n{combined}\n\nTask was: {task}\n\nProvide the single best consensus answer:"
            }],
            max_tokens=800
        )
        return judge_resp.choices[0].message.content
    except Exception as e:
        return f"❌ Error during consensus synthesis: {str(e)}\n\nRaw Responses:\n{combined}"
