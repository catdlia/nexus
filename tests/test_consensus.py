import pytest
import asyncio
import os
from unittest.mock import AsyncMock, MagicMock
from engine.consensus import (
    get_models_zoo,
    get_judge_model,
    triangulate,
    DEFAULT_MODELS_ZOO,
    DEFAULT_JUDGE_MODEL
)

def test_models_zoo_env_configuration(monkeypatch):
    monkeypatch.delenv("NEXUS_MODELS_ZOO", raising=False)
    monkeypatch.delenv("MODELS_ZOO", raising=False)
    assert get_models_zoo() == DEFAULT_MODELS_ZOO

    monkeypatch.setenv("MODELS_ZOO", "model-a, model-b, model-c")
    assert get_models_zoo() == ["model-a", "model-b", "model-c"]

    monkeypatch.setenv("NEXUS_MODELS_ZOO", '["custom-1", "custom-2"]')
    assert get_models_zoo() == ["custom-1", "custom-2"]

def test_judge_model_env_configuration(monkeypatch):
    monkeypatch.delenv("NEXUS_JUDGE_MODEL", raising=False)
    monkeypatch.delenv("JUDGE_MODEL", raising=False)
    assert get_judge_model() == DEFAULT_JUDGE_MODEL

    monkeypatch.setenv("JUDGE_MODEL", "custom-judge")
    assert get_judge_model() == "custom-judge"

@pytest.mark.asyncio
async def test_triangulate_offline_fallback():
    # When no GROQ_API_KEY is available
    events = []
    def callback(evt):
        events.append(evt)

    result = await triangulate(
        task="Build an autonomous sales scraper",
        context="Requirements: scrape leads daily",
        progress_callback=callback,
        client=None
    )
    assert "Consensus Synthesis" in result
    assert "sales scraper" in result
    assert len(events) > 0
    assert any(e.get("event") == "model_completed" for e in events)

@pytest.mark.asyncio
async def test_triangulate_with_error_shielding():
    # Mock AsyncGroq client
    mock_client = MagicMock()
    mock_completions = MagicMock()

    async def mock_create(model, messages, **kwargs):
        if "scout" in model:
            raise RuntimeError(f"Rate limit exceeded on {model}")
        
        mock_resp = MagicMock()
        mock_choice = MagicMock()
        mock_choice.message.content = f"Analysis from {model}: use async queues and workers."
        mock_resp.choices = [mock_choice]
        return mock_resp

    mock_completions.create = AsyncMock(side_effect=mock_create)
    mock_client.chat.completions = mock_completions

    events = []
    def callback(evt):
        events.append(evt)

    result = await triangulate(
        task="Plan high-load data ingestion",
        context="Context: 10M records/sec",
        progress_callback=callback,
        client=mock_client
    )

    # Even though "scout" model failed with RuntimeError, the consensus succeeded!
    assert "Analysis from" in result or "Consensus" in result
    failed_events = [e for e in events if e.get("event") == "model_failed"]
    assert len(failed_events) >= 1
    assert "Rate limit exceeded" in failed_events[0]["error"]

@pytest.mark.asyncio
async def test_triangulate_with_valid_key_not_misclassified_as_offline(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "gsk_prod_key_containing_word_key_998877")
    mock_client = MagicMock()
    mock_completions = MagicMock()

    async def mock_create(model, messages, **kwargs):
        mock_resp = MagicMock()
        mock_choice = MagicMock()
        mock_choice.message.content = "Consensus answer"
        mock_resp.choices = [mock_choice]
        return mock_resp

    mock_completions.create = AsyncMock(side_effect=mock_create)
    mock_client.chat.completions = mock_completions

    result = await triangulate(
        task="Test task",
        context="Context",
        client=mock_client
    )
    assert result == "Consensus answer"
