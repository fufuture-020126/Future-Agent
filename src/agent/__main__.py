"""命令行入口：启动一个交互式问答循环。"""
from .agent import Agent
from .config import Settings


def main() -> None:
    settings = Settings.from_env()
    agent = Agent(settings)
    print("Future-Agent 已启动。输入 exit / quit 退出。")
    while True:
        question = input("\n你: ").strip()
        if question.lower() in {"exit", "quit", "q"}:
            print("已退出。")
            break
        if not question:
            continue
        print(f"Agent: {agent.ask(question)}")


if __name__ == "__main__":
    main()
