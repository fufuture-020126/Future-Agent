"""大模型客户端封装：基于 OpenAI 兼容接口。"""
from openai import OpenAI


class LLMClient:
    """封装一次对话补全请求，便于后续替换或扩展模型调用逻辑。"""

    def __init__(self, api_key: str, base_url: str, model: str) -> None:
        self._model = model
        self._client = OpenAI(api_key=api_key, base_url=base_url)

    def chat(self, messages: list[dict]) -> str:
        response = self._client.chat.completions.create(
            model=self._model,
            messages=messages,
        )
        return response.choices[0].message.content or ""
