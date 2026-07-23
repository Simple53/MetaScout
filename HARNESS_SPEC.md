# MetaScout Universal Agentic Harness Protocol Specification (v2.0)

> **Host-Agnostic, Search-Driven Autonomous Problem Solving & Multimodal Orchestration Standard for AI Agents.**
> 
> *MetaScout is a **Superset** of traditional Agent Package Managers (like Vercel Labs' `find-skills`): It integrates open skill registries (`skills.sh`, Smithery, GitHub) while extending far beyond into search-driven methodology synthesis, pre-flight gatekeeping, sandboxed hot-mounting, and adaptive multimodal presentation.*

---

## ⚠️ 核心硬性规约：已安装 Skill 优先与零环境污染铁律

> [!CAUTION]
> **绝对禁止绕过已有 Skill 随意 `pip/npm` 污染环境**：
> 1. **已安装 Skill 优先审计**：在 Pillar 1 与 Pillar 2 阶段，Agent 必须首先审查系统内置或已安装的专业 Skill（例如：处理 PPT 必须优先加载并调用 `ppt-master`，处理网页设计优先调用 `front-design`）。
> 2. **禁止随意 `pip install`**：严禁未经沙盒隔离直接在宿主环境运行 `pip install` 或写粗糙的临时脚手架脚本。
> 3. **沙盒隔离挂载**：若确实需要新依赖，必须在热插拔隔离沙盒（Subagent Sandbox）中进行，任务完成后自动销毁。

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
|      - 审计已安装专业 Skill          - 优先加载 ppt-master / front-design 等已有 Skill  |
|      - 启发式 Trigger 捕捉             - 生态发现: skills.sh / Smithery / GitHub         |
|                                       - Quality & Security Guard (防随意 pip 污染)      |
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
- **已安装 Skill 审计**：检查当前环境已有专业 Skill（如 `ppt-master`），严禁重复造轮子。
- **意图与痛点解析**：自动捕捉用户需求，包含显式技能寻找（如 "how do I do X", "find a skill for X"）与隐式能力缺口（如购物链接、路线地图、分镜制作、PPT 生成等）。

### Pillar 2: Autonomous Research & Quality Guard (研究与质量安全防线)
- **技能优先与生态工具发现**：优先调用系统现存的 `ppt-master` 等专业 Skill。若需扩展，支持从 `skills.sh` 开放生态索引 (`npx skills find/add`)、Smithery 及 GitHub 中检索。
- **Quality & Security Guard (防环境污染)**：
  - 禁止在主宿主环境中随意运行 `pip/npm install`；
  - 必须在热插拔沙盒中临时加载，用完即毁。

### Pillar 3: Human-in-the-Loop Universal Gatekeeper (通用门禁审查)
- **标准化门禁**：向人类呈现自适应方案蓝图、拟调用的专业 Skill（如 `ppt-master`）、拟输出的多模态呈报样式，等待人类审核批准。

### Pillar 4: Hot-Swappable Execution & Adaptive Multimodal Presentation (解决与多模态呈报)
- **热插拔与沙盒销毁**：在隔离沙盒中按需拉取并装载所需 MCP / Skill / API，完成实际数据获取或计算。完成后自动销毁释放资源。
- **自适应多模态呈报**：输出最契合任务的富媒体交互结果（购买直链、路线地图、AI分镜图、专业 PPT 报告等）。
