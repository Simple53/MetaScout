# MetaScout Host-Agnostic Adapters Guide (v2.4)

> **指南：如何在不同 AI 框架与智能体引擎中部署与接入 MetaScout Harness 架构协议。**

---

## 1. 适配原理 (Architecture Decoupling)

MetaScout Harness 的核心是协议与理念（"发现-研究-门禁-解决&呈报" 闭环），不依赖任何特定 AI 引擎的私有 API。只要 Agent 引擎具备 **能力检测、网络搜索、交互式确认与文件/工具挂载** 能力，即可实现适配。

---

## 2. 门禁与环境隔离适配规则 (v2.4)

- **GUI / 交互式环境 (Gemini / IDE Agent)**：调用 `ask_question` 或 UI Modal。
- **CLI / 非交互环境 (OpenCode, Claude Code CLI)**：采用文本绝对断点 (Turn Halt)，并强制禁止在无用户明确同意文本的情况下自动进行下一个 Turn。
- **Python 环境**：强制使用 `uv` 工具（`uv venv`, `uv pip`, `uv run`），绝不直接调用全局 `pip`。
- **链接真实性校验**：所有输出链接需双源交叉比对，绝对禁止悬空或猜测 URL。
