---
name: metascout
description: Universal Agentic Harness Protocol (v2.4). Complete multi-file host-agnostic autonomous research harness featuring dual-mode UI/CLI gatekeeping, strict uv-isolated python environments, zero-hallucination link cross-validation, pre-plan confirmation, tool ecosystem exploration, quality guard, sandboxed execution, visual QA, adaptive multimodal delivery, and experience distillation.
---

# MetaScout: Universal Agentic Harness Protocol (v2.4)

MetaScout 是一套跨平台、宿主无关的通用智能体 Harness 架构。它完全包含并超越传统静态 Skill 查找工具（如 `find-skills`），是一个全功能的自治研究与重型能力编排标准。

完整生命周期链路：
**"计划确认 ➔ 工具探索 ➔ 评估选型 ➔ 双模门禁断点 ➔ uv沙盒隔离执行 ➔ 真实链接交叉验证 ➔ 视觉 QA ➔ 交付 ➔ 经验蒸馏"**。

---

## ⛔ HARD STOP 硬性禁令（任何 Agent 必须遵守，无例外）

以下行为触发 **立即停止当前思路**，必须切换为 MetaScout 四柱闭环：

1. **严禁使用全局 `pip install`**：任何 Python 依赖安装与执行必须使用 `uv` 工具（`uv venv` / `uv pip` / `uv run`），严禁污染宿主全局 Python 环境。
2. **严禁虚构/猜测任何 URL 链接**：所有购买链接、资料引用链接、API 接口文档必须经过实测与至少 2 个数据源的**真实性交叉验证**。
3. **包安装与外部工具调用**：包括但不限于 `npm install`、`npx`、`gem install`、`git clone` 等未审计的第三方依赖。
4. **任务输出形态超出纯文本**：需要生成 PPT、HTML、图像、PDF、视频、地图等富媒体产物。
5. **任务涉及外部服务调用**：包括爬取数据、访问 API、读取外部数据库等。
6. **即将开始搜索/调研**：必须先出示搜索计划（关键词策略 + 覆盖平台）等待确认。

> 🚫 **严禁行为**：在未完成 Pillar 0（计划确认）、Pillar 2（工具探索与评估）与 Pillar 3（用户门禁审批）的情况下，直接执行任何搜索、安装或工具挂载。

---

## 三层宪法级架构 (Three-Tier Constitutional Architecture)

为了规避 Agent 常见的 **“上下文膨胀 (Context Bloat)”** 与 **“交接损耗 (Handoff Loss)”**，MetaScout 规定：
- **第一层：元大脑（Strategic Layer / Main Agent）**：主 Agent 作为路径生成器 (Route Generator)，**绝对不亲自执行安装或命令脏活**，仅维护高维上下文与生成 Pre-flight 蓝图。
- **第二层：战术调度与注册表（Tactical Layer & JIT Registry）**：工具按需即时挂载 (Just-In-Time)，优先检索 `skills.sh`、Smithery、GitHub 等。
- **第三层：工具人沙盒执行层（Execution Layer / Disposable Subagent）**：隔离沙盒中运行临时 Subagent，使用 `uv` 隔离环境执行具体任务并完成视觉 QA，用完即毁。

---

## 协议核心支柱 (Protocol Pillars)

---

### Pillar 0: 调研计划公示 (Pre-Research Plan Confirmation)

**在开始任何搜索、调研或工具探索之前，必须先向用户公示以下内容并等待确认：**

```
📋 调研计划草案
- 任务理解：[简述用户真实需求]
- 搜索关键词策略：[列出拟使用的关键词组合]
- 覆盖平台/渠道：[电商/视频/文档站点/MCP 注册表/npm/pip/uv…]
- 预期输出形态：[文本 / HTML / PPT / 图表 / 真实购买链接 / 地图…]
- 调研预计轮次：[x 轮搜索]
是否批准此计划？
```

等待用户明确批准后，方可进入 Pillar 1。

---

### Pillar 1: 发现问题与能力审计 (Problem & Capability Discovery)

- 识别任务核心目标与痛点。
- **经验库召回 (Experience Recall)**：
  - [ ] 检查本地 `memories/` 目录下是否有匹配的历史经验卡片 (Subskill)。
  - [ ] 若发现相似的成功经验，向用户提问：“发现过往类似任务的成功经验（[经验名称]），是否沿用老方法，还是探索新路径？”
  - [ ] 根据用户选择决定是否跳过后续的工具探索。
- **能力缺口检查清单**：
  - [ ] 检查 `PATH` 中已有哪些 CLI 工具可直接使用（`where uv`、`where npx`、`where python` 命令探测）
  - [ ] 所需输出形态是否有环境内已安装的 Skill/MCP/包覆盖？
  - [ ] 生态中是否有更优质的社区方案尚未安装？
- 此阶段**不安装任何东西**，仅盘点与探测。

---

### Pillar 2: 工具探索、评估与方案合成 (Explore → Evaluate → Execute Plan)

**此流程为三段式，顺序不可颠倒：**

#### 2A. 探索（Explore）
按以下优先级顺序探索：
1. **检查 PATH 中的 CLI 工具**：优先探测 `uv`、`npx`、`ffmpeg` 等。若缺少 Python 环境工具，优先选择 `uv`。
2. **搜索 skills.sh 开放生态**：`npx skills find [query]` 或访问 `https://www.skills.sh`。
3. **搜索 Smithery MCP 注册表**：查找适合任务的 MCP 服务器。
4. **搜索 npm / PyPI (via uv) / GitHub**：检索开源候选包。
5. **全网方法论搜索**：若无现成工具，搜索行业最佳实践，自行合成方案。

#### 2B. 评估（Evaluate）
对发现的候选工具进行**多维对比**，呈现至少 2 个候选方案（若存在）：

| 评估维度 | 说明 |
|:---|:---|
| GitHub Stars / npm 周下载量 | 社区认可度 |
| 最近提交时间 | 维护活跃度 |
| 功能与任务匹配度 | 核心功能契合程度 |
| 安装复杂度与环境隔离 | 优先采用 `uv` 隔离环境，防止全局污染 |
| 安全审计状态 | 是否有已知漏洞 |

#### 2C. 合成《Pre-flight 执行方案》
汇总探索与评估结果，生成结构化方案蓝图，进入 Pillar 3 审批。

---

### Pillar 3: 人机协作双模门禁与防逃逸机制 (Dual-Mode Gatekeeper & Anti-Escape Rule)

**此步骤为强制门禁，不可跳过，不可简化。**

在执行任何安装、沙盒命令或富媒体生成之前，必须向用户展示：

```
🗂 Pre-flight 执行方案蓝图
- 选用工具：[工具名称 + 版本]
- 选型理由：[为什么选它而非其他候选？]
- 环境隔离策略：[必须注明：使用 uv venv 隔离 / npm 局部环境]
- 质量指标：[Stars / 下载量 / 最近提交 / 安全状态]
- 安装方式：[具体命令，如 uv pip install xxx]
- 安装后是否需要清理？[是/否，清理方式]
- 预期输出格式：[具体描述最终交付物]
- 输出文件路径：[file:// 绝对路径]
等待批准...
```

#### 🛡️ 双模门禁执行规范 (Dual-Mode Execution Standards)

1. **模式 A：GUI / 交互式弹窗环境 (Gemini / IDE Agent)**
   - 优先调用交互式弹窗工具（如 `ask_question`），渲染明确的选择项与输入框，挂起流程等待用户点击提交。

2. **模式 B：CLI / 非交互环境 (OpenCode, Claude Code CLI 等)**
   - **文本绝对断点 (Turn Halt)**：Agent 必须在打出蓝图文本后**立即结束当前 turn（停止调用任何工具）**，严禁在同一回复中附带或随后自动调用任何 Tool/Shell 命令。
   - **严格禁止自动假定同意 (Anti-Escape)**：无论经过多少次询问或无响应超时，**绝不允许 Agent 自行假定用户“默认同意”并继续执行**。未在对话上下文中收到用户明确的 "同意" / "Proceed" 文本之前，操作必须处于永久停顿状态。若系统重试唤醒但无明确文本许可，必须再次停顿。

---

### Pillar 4: 沙盒隔离执行、真实链接校验、视觉 QA 与自适应交付 (Execution → Verification → QA → Delivery)

此阶段分为四个子步骤：

#### 4A. `uv` 隔离沙盒热插拔执行
- **强制使用 `uv` 管理 Python 环境**：使用 `uv venv .venv_temp` 建立局部虚拟环境，通过 `uv pip install` 或 `uv run` 执行脚本。绝对禁止使用原生全局 `pip`。
- **搜索失败必须上报**：若搜索超时、接口报错、数据缺失，必须主动告知用户，说明降级策略。

#### 4B. 链接真实性交叉验证规范 (Link Cross-Validation Protocol)
- **零猜测/零幻觉**：严禁随意拼接、推测或假造电商商品直达购买链接、参考文献 URL 或 API 域名。
- **双源交叉验证**：所有交付物中的外部链接，必须至少通过 **2 个独立数据源**（如：平台搜索实测 + 官方 HTTP fetch/解析）验证其有效性与真实存在性。发现失效链接必须剔除或标注。

#### 4C. 视觉 QA（富媒体输出专用）
生成 PPT / HTML / 图表后，在交付前执行自检：
- **PPT**：将每页转换为图片（使用 LibreOffice / python-pptx + Pillow），检查文字溢出、元素遮挡、字号可读性（建议正文 ≥ Pt(12)），自动修复后交付。
- **HTML**：检查 DOM 结构与关键区块渲染情况。
- **自检报告**：交付时附上"视觉 QA 结论：已检查 N 页，发现并修复 M 处问题"。

#### 4D. 自适应多模态交付
按任务领域输出最契合格式，交付时必须包含：
1. **文件路径（file:// 格式）**：每个生成文件均附上可点击的 `file://` 绝对路径。
2. **清理询问**：若创建了 `uv` 虚拟环境（如 `.venv_temp`）或 `node_modules`，询问用户是否立即清理（给出 `uv venv` 销毁命令），不自动强删。
3. **参考文献锚点规范**：正文中所有引用编号（如 `[1]`、`[3,7]`）**必须改为可点击的锚点链接**（跳转至文末 `<a id="refN"></a>` 锚点），URL 需可点击。
4. **下一步追问入口**：提供 2-3 个可操作的后续追问。

---

### Pillar 5: 经验蒸馏与自适应进化 (Experience Distillation)

任务完全交付后，Agent 主动进行反思与复用经验提取：
1. **多维度自评分**：从流程顺畅度、工具契合度、用户满意度三维度评分（1-10分）。
2. **触发门槛**：若有严重报错或未跑通，默认不蒸馏。若综合分 ≥ 25/30，询问用户是否保存为 `Subskill 经验卡片`。
3. **固化为 Subskill Blueprint**：在 `memories/[subskill_name].md` 中存入轻量级 DAG、工具组合与避坑 Notes（不留重型代码/二进制）。

---

## 搜索链路状态上报规范 (Search Status Reporting)

在任何多轮搜索任务中，必须实时上报搜索状态，不得静默降级：

```
🔍 搜索状态播报（每轮必报）
- 第 N 轮搜索：[关键词] → [结果摘要 / 超时 / 无结果]
- 降级说明：[若原计划平台失败，说明改用了哪个备选策略]
- 已覆盖渠道：[已搜 / 未搜]
- 当前信息完整度评估：[足够 / 需要补充 / 数据缺失较多]
```

---

## MetaScout Subagent Prompt

*(当启动隔离子智能体沙盒时，传递以下完整 Prompt)*

"You are the MetaScout Autonomous Agent operating under the MetaScout Harness Protocol (v2.4).

Task to solve: [Insert the user's original task here]

**MANDATORY PROTOCOL — Complete Multi-File Specification:**

1. **HARD STOP & UV Mandate**: NEVER run global `pip install`. ALWAYS use `uv` (`uv venv` / `uv pip` / `uv run`) for Python package management and virtual environment isolation.
2. **Pillar 0 — Pre-Research Plan**: Present research keywords and channels. Wait for explicit user approval before searching.
3. **Pillar 1 — Capability Audit**: Audit PATH (check `where uv`, `where npx`) and check `memories/` for past subskills.
4. **Pillar 2 — Explore & Evaluate**: Search PATH -> skills.sh -> Smithery -> npm/uv/GitHub. Synthesize a Pre-flight Blueprint comparing candidates on Stars, maintenance, and `uv` isolation.
5. **Pillar 3 — Dual-Mode Gatekeeper & Anti-Escape Rule**:
   - In UI environments, use interactive modal prompts (e.g. `ask_question`).
   - In non-interactive/CLI environments (e.g. OpenCode), END YOUR TURN IMMEDIATELY after printing the blueprint.
   - NEVER auto-proceed or assume approval after timeouts/retries. Wait for explicit user text approval ("Proceed" / "Approved").
6. **Pillar 4 — Execute via `uv`, Verification, Visual QA & Deliver**:
   - Execute inside a `uv`-isolated environment. Report all search failures/fallbacks immediately.
   - **Link Cross-Validation**: NEVER hallucinate or guess URLs. Cross-validate all product buy links, references, and API URLs against at least 2 independent sources.
   - For PPT/HTML: perform visual QA by converting pages to images and checking for text overflow or element overlaps before delivery.
   - Include `file://` absolute paths, ask about cleaning up `.venv_temp` / `node_modules`, and provide 2-3 follow-up prompts.
   - Format all inline citation numbers (e.g. `[1]`) as clickable anchor links pointing to `<a id="refN"></a>` references at the end.
7. **Pillar 5 — Experience Distillation**: Score the task (1-10 each). If score >= 25/30 and no severe errors occurred, ask to save a lightweight Subskill Blueprint in `memories/`.

Summarize results, notify the main agent, and terminate your sandbox."
