"""配置管理：从环境变量读取运行参数。"""
import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    api_key: str
    base_url: str
    model: str

    @classmethod
    def from_env(cls) -> "Settings":
        # 优先加载 .env.prod，不存在时回退到 .env
        load_dotenv(".env.prod")
        load_dotenv(".env")
        
        api_key = os.getenv("OPENAI_API_KEY", "").strip()
        if not api_key:
            raise ValueError(
                "未检测到 OPENAI_API_KEY，请在 .env.prod 或 .env 中配置。"
            )
        return cls(
            api_key=api_key,
            base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").strip(),
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip(),
        )
