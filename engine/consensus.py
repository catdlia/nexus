import asyncio
import os
import json
import time
from typing import List, Dict, Any, Optional, Callable
from groq import AsyncGroq

DEFAULT_MODELS_ZOO = [
    "meta-llama/llama-4-scout-17b-16e-instruct",
    "llama-3.3-70b-versatile",
    "qwen/qwen3-32b",
    "openai/gpt-oss-120b",
]
DEFAULT_JUDGE_MODEL = "llama-3.1-8b-instant"

def get_models_zoo() -> List[str]:
    """Retrieves models zoo from environment or default."""
    env_zoo = os.getenv("NEXUS_MODELS_ZOO") or os.getenv("MODELS_ZOO")
    if env_zoo:
        try:
            if env_zoo.strip().startswith("["):
                return json.loads(env_zoo)
            return [m.strip() for m in env_zoo.split(",") if m.strip()]
        except Exception:
            pass
    return list(DEFAULT_MODELS_ZOO)

def get_judge_model() -> str:
    """Retrieves judge model from environment or default."""
    return os.getenv("NEXUS_JUDGE_MODEL") or os.getenv("JUDGE_MODEL") or DEFAULT_JUDGE_MODEL

MODELS_ZOO = get_models_zoo()
JUDGE_MODEL = get_judge_model()

async def triangulate(
    task: str, 
    context: str, 
    progress_callback: Optional[Callable[[Dict[str, Any]], Any]] = None,
    client: Optional[AsyncGroq] = None
) -> str:
    """
    Run task through model zoo in parallel, with error shielding per model,
    progress event emissions, and judge synthesis with graceful fallback.
    """
    api_key = os.getenv("GROQ_API_KEY")
    key_clean = api_key.strip().lower() if api_key else ""
    is_offline = (
        not key_clean
        or key_clean in ["key", "mock", "test", "dummy", "none", "placeholder", "your_api_key", "your_key_here"]
        or key_clean.startswith(("mock_", "test_", "dummy_"))
    )
    if client is None and not is_offline:
        client = AsyncGroq(api_key=api_key)
        
    zoo = get_models_zoo()
    judge = get_judge_model()
    
    # Offline or Mock Mode if no valid client is provided
    if not client:
        if progress_callback:
            for m in zoo:
                try:
                    res = progress_callback({
                        "event": "model_completed", 
                        "model": m, 
                        "status": "success", 
                        "latency_ms": 120, 
                        "preview": "Modular pipeline suggested."
                    })
                    if asyncio.iscoroutine(res):
                        await res
                except Exception:
                    pass
        return f"[Consensus Synthesis by {judge} (Offline Mode)]:\nRecommended optimal execution plan based on {len(zoo)} models for task: {task}."

    async def query_single_model(model_name: str) -> Dict[str, Any]:
        start_t = time.time()
        if progress_callback:
            try:
                res = progress_callback({"event": "model_started", "model": model_name, "timestamp": start_t})
                if asyncio.iscoroutine(res):
                    await res
            except Exception:
                pass

        try:
            resp = await client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": "You are an expert AI architect. Be concise, rigorous, and actionable."},
                    {"role": "user", "content": f"Context: {context}\n\nTask: {task}"}
                ],
                max_tokens=1000
            )
            elapsed = int((time.time() - start_t) * 1000)
            content = resp.choices[0].message.content or ""
            
            if progress_callback:
                try:
                    res = progress_callback({
                        "event": "model_completed",
                        "model": model_name,
                        "status": "success",
                        "latency_ms": elapsed,
                        "preview": content[:120] + "..." if len(content) > 120 else content
                    })
                    if asyncio.iscoroutine(res):
                        await res
                except Exception:
                    pass
            return {"model": model_name, "success": True, "content": content, "latency_ms": elapsed}
        except Exception as e:
            elapsed = int((time.time() - start_t) * 1000)
            err_msg = str(e)
            if progress_callback:
                try:
                    res = progress_callback({
                        "event": "model_failed",
                        "model": model_name,
                        "status": "failed",
                        "latency_ms": elapsed,
                        "error": err_msg
                    })
                    if asyncio.iscoroutine(res):
                        await res
                except Exception:
                    pass
            return {"model": model_name, "success": False, "error": err_msg, "latency_ms": elapsed}

    # Parallel query with per-model error shielding
    model_tasks = [query_single_model(m) for m in zoo]
    results = await asyncio.gather(*model_tasks, return_exceptions=True)

    successful_opinions = []
    for idx, r in enumerate(results):
        if isinstance(r, dict) and r.get("success"):
            successful_opinions.append(f"[{r['model']}]:\n{r['content']}")
        else:
            model_name = zoo[idx] if idx < len(zoo) else "unknown"
            err = r.get("error") if isinstance(r, dict) else str(r)
            successful_opinions.append(f"[{model_name}]: (Warning: execution error - {err})")

    combined = "\n\n".join(successful_opinions)

    # Synthesize with Judge
    if progress_callback:
        try:
            res = progress_callback({"event": "judge_started", "judge_model": judge})
            if asyncio.iscoroutine(res):
                await res
        except Exception:
            pass

    try:
        judge_resp = await client.chat.completions.create(
            model=judge,
            messages=[{
                "role": "user",
                "content": (
                    f"You are the Consensus Judge synthesizing expert opinions into a unified plan.\n\n"
                    f"Expert Opinions:\n{combined}\n\n"
                    f"Original Task: {task}\n"
                    f"Context: {context}\n\n"
                    f"Synthesize the single best, authoritative consensus answer:"
                )
            }],
            max_tokens=1000
        )
        final_consensus = judge_resp.choices[0].message.content or ""
        if progress_callback:
            try:
                res = progress_callback({"event": "judge_completed", "judge_model": judge, "status": "success"})
                if asyncio.iscoroutine(res):
                    await res
            except Exception:
                pass
        return final_consensus
    except Exception as e:
        if progress_callback:
            try:
                res = progress_callback({"event": "judge_failed", "judge_model": judge, "error": str(e)})
                if asyncio.iscoroutine(res):
                    await res
            except Exception:
                pass
        return f"[Consensus Fallback (Judge model fallback)]: Unified synthesis of available opinions:\n\n{combined}"
