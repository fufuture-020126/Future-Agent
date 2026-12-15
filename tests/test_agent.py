"""基础单元测试：验证 Agent 的问答与上下文维护逻辑。"""
import os
from unittest.mock import patch

import pytest

from agent.agent import Agent
from agent.config import Settings


def _settings() -> Settings:
    return Settings(
        api_key="test-key",
        base_url="https://example.com/v1",
        model="test-model",
    )


def test_from_env_requires_api_key() -> None:
    with patch.dict(os.environ, {}, clear=True), patch("agent.config.load_dotenv"):
        with pytest.raises(ValueError):
            Settings.from_env()


@patch("agent.agent.LLMClient")
def test_ask_returns_answer(mock_client) -> None:
    mock_client.return_value.chat.return_value = "测试回答"
    assert Agent(_settings()).ask("问题") == "测试回答"


@patch("agent.agent.LLMClient")
def test_history_accumulates(mock_client) -> None:
    snapshots: list[list[dict]] = []

    def fake_chat(messages: list[dict]) -> str:
        snapshots.append(list(messages))
        return "回答一" if len(snapshots) == 1 else "回答二"

    mock_client.return_value.chat.side_effect = fake_chat
    agent = Agent(_settings())
    agent.ask("问题一")
    agent.ask("问题二")
    assert snapshots[1] == [
        {"role": "user", "content": "问题一"},
        {"role": "assistant", "content": "回答一"},
        {"role": "user", "content": "问题二"},
    ]
