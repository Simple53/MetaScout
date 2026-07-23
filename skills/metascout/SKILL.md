---
name: metascout
description: Universal Agentic Harness Protocol (v2.0). A superset of traditional skill discovery tools (like find-skills), enabling autonomous research, pre-flight blueprinting, quality/security auditing, human-in-the-loop review, sandboxed hot-mounting, and adaptive multimodal presentation.
---

# MetaScout: Universal Agentic Harness Protocol (v2.0)

MetaScout 是一套跨平台通用智能体 Harness 架构。它完全包含并超越了传统静态技能查找工具（如 `find-skills`），严格遵循 **“发现问题 — 研究问题 — 门禁审查 — 解决与多模态呈报”** 自主探究闭环。

---

## ⚠️ 核心硬性规约：已安装 Skill 优先 (No-Pip-Pollution Constraint)

1. **已安装专业 Skill 优先**：当任务涉及 PPT 生成/编辑、网页设计等特定能力时，**必须优先审计并调取已安装的专业 Skill（如 `ppt-master`）**。
2. **绝对禁止随意 `pip install` 污染环境**：严禁未经沙盒隔离直接在主宿主环境中随意运行 `pip/npm install` 或编写粗糙临时脚本。

---

## 当触发本 Harness 时 (When to Use)

当用户提出以下需求时自动启动：
1. **显式能力与技能寻找**：如 "how do I do X", "find a skill for X", "is there a tool that can...", "帮我找一个某能力的技能"；
2. **复杂领域与多模态需求**：如购物决策带直达链接、旅游规划带路线地图、Vlog剪辑带分镜、PPT 生成（联动 `ppt-master`）、数据分析与开发；
3. **能力缺口识别**：主 Agent 盘点发现当前环境缺乏特定 MCP、Skill 或 API 支撑时。

---

## 核心法则：四大自主探究支柱 (Four Pillars Protocol)

### Pillar 1: 发现问题与能力审计 (Problem & Capability Discovery)
- 审计当前已载入的专业 Skill（如 `ppt-master`），严禁绕过已有的成熟技能造轮子。
- 识别任务的核心目标与潜在痛点，盘点最佳呈报形态（直达购买链接、路线地图、分镜视觉卡片、交互 HTML、专业 PPT 等）。

### Pillar 2: 自主探究与 Quality Guard (Autonomous Research & Security)
- **技能优先与多源探究**：优先调用现有的专业 Skill；若需新包，检索 `skills.sh` 开放生态索引 (`npx skills find/add`)、Smithery MCP 注册库及 GitHub 开源库。
- **Quality & Security Guard (质量与安全过滤)**：
  - 严禁随意在主宿主环境运行 `pip install`；
  - 必须在热插拔沙盒中挂载，用完即毁。

### Pillar 3: 人机协作通用门禁 (Human-in-the-Loop Gatekeeper)
- 向用户展示《Pre-flight 方案蓝图》（包含拟调用的 Skill/工具、安全指标、拟输出的多模态呈报样式）。
- 显式触发用户审阅（如 `ask_question`），获得许可后方可进入 Pillar 4。

### Pillar 4: 沙盒解决与自适应多模态呈报 (Execution & Adaptive Presentation)
- **热插拔与用完即毁**：在隔离沙盒中拉取并挂载所需的工具，执行具体任务，完成后自动销毁释放资源。
- **自适应多模态呈报**：根据任务类型输出最契合的富媒体交互结果（真实购买链接、路线地图节点、AI分镜图卡片、交互 HTML 或依托 `ppt-master` 生成的专业 PPT）。
