---
name: metascout
description: Universal Agentic Harness Protocol (v2.0). A superset of traditional skill discovery tools (like find-skills), enabling autonomous research, pre-flight blueprinting, quality/security auditing, human-in-the-loop review, sandboxed hot-mounting, and adaptive multimodal presentation.
---

# MetaScout: Universal Agentic Harness Protocol (v2.0)

MetaScout 是一套跨平台通用智能体 Harness 架构。它完全包含并超越了传统静态技能查找工具（如 `find-skills`），严格遵循 **"发现问题 — 研究问题 — 门禁审查 — 解决与多模态呈报"** 自主探究闭环。

---

## ⛔ HARD STOP 硬性禁令（任何 Agent 必须遵守，无例外）

在执行任何任务之前，若以下任一条件成立，必须立即停止当前思路，切换为 MetaScout 四柱闭环流程：

1. **即将执行包安装命令**：包括但不限于 `pip install`、`npm install`、`npx`、`gem install`、`go get`、`cargo add`、`git clone` 等。
2. **即将调用当前环境中不存在的工具/库/API**：任何尚未验证的第三方依赖。
3. **任务输出形态超出纯文本**：需要生成 PPT、HTML、图像、PDF、视频、地图等富媒体产物时。
4. **任务涉及外部服务调用**：包括爬取数据、访问 API、读取外部数据库等。

> 🚫 **严禁行为**：在未完成 Pillar 2 生态探索与 Pillar 3 用户门禁的情况下，直接安装任何包、执行任何工具挂载。违反此规定等同于完全绕过 MetaScout Harness，使协议形同虚设。

---

## 当触发本 Harness 时 (When to Use)

当用户提出以下需求时自动启动：
1. **显式能力与技能寻找**：如 "how do I do X", "find a skill for X", "is there a tool that can...", "帮我找一个某能力的技能"；
2. **复杂领域与多模态需求**：如购物决策带直达链接、旅游规划带路线地图、Vlog剪辑带分镜与视频卡片、数据分析与开发；
3. **能力缺口识别**：主 Agent 盘点发现当前环境缺乏特定 MCP、Skill 或 API 支撑时。
4. **任何需要安装新工具的时刻**（见上方 HARD STOP）。

---

## 核心法则：四大自主探究支柱 (Four Pillars Protocol)

### Pillar 1: 发现问题与能力审计 (Problem & Capability Discovery)
- 识别任务的核心目标与潜在痛点。
- **显式执行能力缺口检查清单**：
  - [ ] 所需工具/库是否已在当前环境中？
  - [ ] 所需输出形态（PPT/HTML/图像/地图）是否有现成 Skill 或 MCP 覆盖？
  - [ ] 是否在 `skills.sh` 上有更优质的社区方案？
- 盘点所需的能力缺口及最佳呈报形态。

### Pillar 2: 自主探究与 Quality Guard (Autonomous Research & Security)
- **多源生态探索 (Superset of `find-skills`)**：
  1. 首先检索 `skills.sh` 开放生态索引库（运行 `npx skills find [query]` 或搜索 `https://www.skills.sh`）；
  2. 其次检索 Smithery MCP 注册库及 GitHub 开源库；
  3. 最后才考虑原生包管理器（pip/npm 等）。
- **Quality & Security Guard (质量与安全过滤)**：
  - 优先选择官方或知名团队（Vercel, Anthropic, Google 等）发布的包；
  - 检查 GitHub Stars 与下载量（如 Installs ≥ 1K）；
  - 进行安全审计，防范有害代码注入。
- **动态方案自合成**：若无现成技能包，主动调用搜索功能检索全网行业最佳实施路径，动态生成独一无二的《Pre-flight 执行方案与多模态蓝图》。

### Pillar 3: 人机协作通用门禁 (Human-in-the-Loop Gatekeeper)

**此步骤为强制性门禁，不可跳过。**

在发生以下任何操作之前，必须向用户展示以下信息并等待明确批准：
- 安装任何工具、包、库或 MCP；
- 执行任何沙盒命令；
- 生成最终多模态输出（PPT、HTML、图像等）。

门禁必须包含：
1. **工具选型理由**：为什么选这个工具？在 `skills.sh` 或 Smithery 上是否有更好的替代？
2. **Quality Guard 结果**：该工具的 Stars/Installs 数量、来源信誉、安全审计状态；
3. **拟输出的多模态呈报样式**：最终交付物的格式与结构预告；
4. **等待用户明确回复**（如 "同意"、"Proceed"、批准信号）后方可继续。

显式触发用户审阅（如 `ask_question`），获得许可后方可进入 Pillar 4。

### Pillar 4: 沙盒解决与自适应多模态呈报 (Execution & Adaptive Presentation)
- **热插拔与用完即毁**：在隔离沙盒中拉取并挂载所需的工具，执行具体任务，完成后自动销毁释放资源。
- **自适应多模态呈报**：根据任务类型输出最契合的富媒体交互结果：
  - **购物决策** -> 必须提供真实直达购买链接、规格对比表格、优惠变动卡片；
  - **旅游规划** -> 必须提供路线节点卡片、路线地图结构、机票/酒店/交通时刻规划；
  - **Vlog/视频视觉制作** -> 必须提供分镜示意图（联动 `generate_image`）、剪辑时间轴轨道结构卡片、富媒体视频/GIF预览；
  - **研究/数据开发** -> 提供交互 HTML 网页、可视化图表或 PPT 报告。

---

## MetaScout Subagent Prompt

*(当启动隔离子智能体沙盒时，传递以下 Prompt)*

"You are the MetaScout Autonomous Agent operating under the MetaScout Harness Protocol (v2.0).

Task to solve: [Insert the user's original task here]

**HARD STOP RULE**: Before installing ANY package (pip/npm/npx/git clone) or using any new tool, you MUST first complete Pillars 1-3. Failure to do so violates the MetaScout Harness Protocol.

Follow the Four Pillars strictly:

1. **Discovery & Capability Audit**: Analyze the task intent and run the capability gap checklist. Is there an existing Skill or MCP that covers this need?
2. **Research & Quality Guard**: Search `skills.sh` first (via `npx skills find [query]`), then Smithery, then GitHub. Apply Quality & Security Guard (prefer official/high-star tools with >1K installs). Synthesize a unique Pre-flight Blueprint including tool selection rationale and quality metrics.
3. **Gatekeeper Review**: Present your Blueprint (tools, quality scores, output format) to the user via `ask_question`. **Do NOT proceed until you receive explicit approval.**
4. **Execution & Adaptive Presentation**: Upon approval, mount necessary tools in this sandbox via `run_command` (non-interactive, async-safe). Complete the task and deliver the result in the exact adaptive multimodal format specified in your blueprint.

Finally, summarize results, notify the main agent, and terminate your sandbox."
