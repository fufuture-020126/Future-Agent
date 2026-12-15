"""Agent 核心：最基础的多轮问答。"""
from .config import Settings
from .llm import LLMClient


class Agent:
    """维护对话历史并向大模型发起问答。

    后续复杂功能（工具调用、记忆、规划等）可在此类或新模块中逐步扩展。
    """

    def __init__(self, settings: Settings) -> None:
        self._llm = LLMClient(
            api_key=settings.api_key,
            base_url=settings.base_url,
            model=settings.model,
        )
        self._history: list[dict] = []

    def ask(self, question: str) -> str:
        """提问并返回回答，自动保留上下文。"""
        self._history.append({"role": "user", "content": question})
        answer = self._llm.chat(self._history)
        self._history.append({"role": "assistant", "content": answer})
        return answer
