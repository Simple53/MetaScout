# MetaScout Universal Agentic Harness Protocol Specification (v2.0)

> **Host-Agnostic, Search-Driven Autonomous Problem Solving & Multimodal Orchestration Standard for AI Agents.**
> 
> *MetaScout is a **Superset** of traditional Agent Package Managers (like Vercel Labs' `find-skills`): It integrates open skill registries (`skills.sh`, Smithery, GitHub) while extending far beyond into search-driven methodology synthesis, pre-flight gatekeeping, sandboxed hot-mounting, and adaptive multimodal presentation.*

---

## 1. 概述与核心哲学

**MetaScout Harness** 是一套跨平台、宿主无关（Host-Agnostic）的通用智能体 Harness 架构标准与协议规范。

它摒弃了传统 Agent 仅能“静态依赖预设 SOP”或仅能“盲目查找/安装静态包 (`find-skills`)”的瓶颈，构建了一个**能力完全包含并超越传统包管理**的 **“发现问题 — 研究问题 — 门禁审查 — 解决与多模态呈报”** 通用自主探究闭环。

```
+-----------------------------------------------------------------------------------------+
|                  MetaScout Universal Agentic Harness Protocol (v2.0)                    |
+-----------------------------------------------------------------------------------------+
|                                                                                         |
|   1. 发现问题 (Discovery)     ──►   2. 研究问题 (Autonomous Research)                   |
|      - 任务意图与能力缺口解析          - 生态发现: skills.sh / Smithery / GitHub         |
|      - 启发式 Trigger 捕捉             - Quality & Security Guard (安全/质量过滤)        |
|                                       - 动态方法论与《Pre-flight 方案蓝图》合成          |
|                                                                                         |
|                                         │                                               |
|                                         ▼                                               |
|   4. 解决与呈报 (Execution)   ◄──   3. 门禁审查 (Human-in-the-Loop Gatekeeper)           |
|      - 沙盒热插拔 (用完即毁)           - 展示 Pre-flight 方案蓝图与多模态预告             |
|      - 自适应多模态结果呈现            - 获得人类显式审批授权                              |
|                                                                                         |
+-----------------------------------------------------------------------------------------+
```

---

## 2. 四大自主探究支柱 (Four Pillars)

### Pillar 1: Problem & Capability Discovery (发现与审计)
- **意图与痛点解析**：自动捕捉用户需求，包含显式技能寻找（如 "how do I do X", "find a skill for X"）与隐式能力缺口（如购物链接、路线地图、分镜制作、复杂数据分析）。
- **能力边界审计**：盘点当前环境已有的工具与缺失的能力。

### Pillar 2: Autonomous Research & Quality Guard (研究与质量安全防线)
- **生态库与方法论双轮驱动**：
  1. **生态工具发现 (Superset of `find-skills`)**：支持从 `skills.sh` 开放生态索引 (`npx skills find/add`)、Smithery MCP 注册表以及 GitHub 原生仓库中检索工具。
  2. **质量与安全防线 (Quality & Security Guard)**：
     - **来源与权威度**：优先选择官方或知名团队（Vercel, Anthropic, Google 等）维护的技能；
     - **热度与验证**：参考 GitHub Stars、安装量（如 Installs ≥ 1K）及社区评价；
     - **安全审计**：过滤未经验证的代码，防止恶意指令注入。
  3. **方法论自合成**：针对没有现成包的任务，通过全网搜索行业最佳实施路径，动态合成一份独一无二的《Pre-flight 执行方案与多模态呈现蓝图》。

### Pillar 3: Human-in-the-Loop Universal Gatekeeper (通用门禁审查)
- **标准化门禁**：在发起工具拉取、沙盒命令执行或多模态渲染之前，触发门禁交互（CLI/GUI/`ask_question`）。
- **审查内容**：向人类呈现自适应方案蓝图、拟拉取的工具依赖与质量安全指标、预计交付的多模态呈报样式，等待人类审核批准。

### Pillar 4: Hot-Swappable Execution & Adaptive Multimodal Presentation (解决与多模态呈报)
- **热插拔与沙盒销毁**：在隔离沙盒中拉取并装载所需 MCP / Skill / API，完成实际数据获取或计算。完成后自动销毁释放资源（不同于传统包管理器的永久污染）。
- **自适应多模态呈报**：输出最契合任务的富媒体交互结果（购买直链、路线地图、AI分镜图、交互 HTML/PPT 等）。

---

## 3. 方案蓝图 (Pre-flight Blueprint Scheme) 格式规范

```json
{
  "task_id": "auto-generated-uuid",
  "domain_classification": "Video_Editing / E_Commerce / Travel_Planning / Custom",
  "discovery_source": {
    "ecosystem_skills": ["skills.sh/vercel-labs/find-skills", "smithery/mcp-server"],
    "security_guard_status": "Passed (Official Source / 1K+ Installs)"
  },
  "research_insights": "基于全网搜索整理出的行业最佳实施方法...",
  "proposed_methodology": [
    "Step 1: 自主探索...",
    "Step 2: 工具挂载...",
    "Step 3: 自适应渲染..."
  ],
  "output_multimodal_blueprint": {
    "primary_format": "Interactive HTML & Multimodal Markdown",
    "rich_elements": ["generate_image分镜图", "购买直达链接", "地图路线节点"]
  }
}
```
