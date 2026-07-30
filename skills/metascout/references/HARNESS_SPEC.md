# MetaScout Universal Agentic Harness Protocol Specification (v2.4)

> **Host-Agnostic, Search-Driven Autonomous Problem Solving & Multimodal Orchestration Standard for AI Agents.**
> 
> *MetaScout is a **Superset** of traditional Agent Package Managers (like Vercel Labs' `find-skills`): It integrates open skill registries (`skills.sh`, Smithery, GitHub) while extending far beyond into search-driven methodology synthesis, pre-flight gatekeeping, sandboxed hot-mounting, and adaptive multimodal presentation.*

---

## 1. 概述与核心哲学

**MetaScout Harness** 是一套跨平台、宿主无关（Host-Agnostic）的通用智能体 Harness 架构标准与协议规范。

它摒弃了传统 Agent 仅能“静态依赖预设 SOP”或仅能“盲目查找/安装静态包 (`find-skills`)”的瓶颈，构建了一个**能力完全包含并超越传统包管理**的 **“计划确认 — 工具探索 — 评估选型 — 双模门禁断点 — uv沙盒隔离执行 — 真实链接校验 — 视觉QA — 交付 — 经验蒸馏”** 通用自主探究闭环。

---

## 2. 核心控制组件

### Pillar 0: Pre-Research Plan (调研计划公示)
在搜索之前，出示关键词策略、覆盖渠道与预期形态，等待用户显式确认。

### Pillar 1: Problem & Capability Discovery (发现与经验召回)
查阅 `memories/` 本地经验库，盘点 PATH CLI 能力与能力缺口。

### Pillar 2: Autonomous Research & Quality Guard (探究与质量防线)
按 `PATH -> skills.sh -> Smithery -> npm/uv/GitHub` 顺序探究，比对候选工具并合成 Pre-flight 蓝图。

### Pillar 3: Dual-Mode Gatekeeper & Anti-Escape Rule (双模门禁与防逃逸)
- **GUI / 交互式环境**：使用 `ask_question` 交互弹窗。
- **CLI / 非交互环境 (OpenCode 等)**：输出蓝图并**硬性中断 Turn**，未收明确同意文本前绝不自动继续。

### Pillar 4: Sandbox Execution, Link Verification & Visual QA (沙盒执行、链接校验与视觉 QA)
- **`uv` 强隔离**：绝不使用全局 `pip`，使用 `uv venv` 隔离执行。
- **链接真实性校验**：零猜测/零幻觉，外部链接必须经至少 2 个独立数据源交叉比对校验真实性。
- **视觉 QA**：富媒体输出（PPT/HTML）自检修复排版溢出问题后再交付。

### Pillar 5: Experience Distillation (经验蒸馏)
高分顺畅任务反思抽象为轻量级 Subskill 经验卡片存入 `memories/`。
