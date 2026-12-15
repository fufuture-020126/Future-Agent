# Future-Agent

一个自建的 Agent 项目，会持续迭代更新。

## 项目目的

本项目用于从零搭建和迭代一个属于自己的 Agent 系统。这里会持续记录设计思路、实现过程与实验成果，并随着时间不断更新和完善。

目前仅实现最基础的多轮问答功能，后续会逐步加入工具调用、记忆、规划等复杂功能。

## 技术栈

- Python 3.10+（建议 3.10–3.13；当前 3.15 尚无兼容的 `openai` 包）
- OpenAI 兼容接口（可对接 OpenAI / DeepSeek / 通义等任意兼容服务）

## 项目结构

```
Future-Agent/
├── pyproject.toml          # 项目元数据与依赖
├── .env.example            # 环境变量模板（API Key 留空）
├── src/
│   └── agent/
│       ├── __init__.py
│       ├── __main__.py     # 命令行入口
│       ├── config.py       # 配置读取
│       ├── llm.py          # 大模型客户端封装
│       └── agent.py        # Agent 核心（基础问答）
└── tests/
    └── test_agent.py       # 基础单元测试
```

## 快速开始

1. 安装依赖：

```bash
pip install -e ".[dev]"
```

2. 复制环境变量模板并填写 API Key：

```bash
cp .env.example .env
# 或生产环境配置（优先级更高）
cp .env.example .env.prod
```

编辑 `.env` 或 `.env.prod`，填写 `OPENAI_API_KEY`，按需调整 `OPENAI_BASE_URL` 和 `OPENAI_MODEL`。

**配置优先级**：`.env.prod` > `.env`（优先使用 `.env.prod`，不存在时才读取 `.env`）

3. 启动问答：

```bash
python -m agent
```

输入问题即可对话，输入 `exit` 退出。

## 运行测试

```bash
pytest
```

## 状态

**当前版本：v0.1.0**

✅ 已完成：
- 完整的项目基础框架（配置管理、LLM 客户端、Agent 核心、CLI 入口）
- 基础多轮问答功能（自动保留对话上下文）
- 单元测试覆盖核心逻辑
- 自动提交前更新 README 的 skill（`.workbuddy/skills/auto-update-readme/`）

🔜 后续计划：
- 工具调用能力（Function Calling）
- 记忆系统（短期/长期记忆）
- 任务规划与执行
- 更多...
