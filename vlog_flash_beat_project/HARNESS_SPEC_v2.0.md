# MetaScout Universal Agentic Harness Protocol Specification (v2.0.0)

> **Host-Agnostic, Search-Driven Autonomous Problem Solving & Multimodal Orchestration Standard for AI Agents.**

---

## 1. 概述与核心哲学

**MetaScout Harness v2.0.0** 是一套跨平台、宿主无关（Host-Agnostic）的通用智能体 Harness 架构标准与协议规范。

它旨在打破传统 AI Agent “死板依赖预设 SOP/静态工具” 的瓶颈，构建一个完整的 **“发现问题 — 研究问题 — 门禁审查 — 解决与多模态呈报”** 自主探究闭环。

---

## 2. 四大自主探究支柱 (Four Pillars Architecture)

### Pillar 1: Problem & Capability Discovery (发现与审计)
- **意图深度提取**：识别用户任务的核心目标，分析完成该任务必须交付的产出物形态。
- **能力边界审计**：盘点当前环境已有的能力与缺失的工具/API/技能。

### Pillar 2: Autonomous Research & Blueprint Synthesis (研究与方案合成)
- **搜索驱动探究**：主动使用网络搜索能力，检索全网关于该特定任务的专业实施路径、最新行业规范、优秀案例格式。
- **自适应蓝图合成**：拒绝套用死板固定模板。动态合成一份独一无二的《Pre-flight 执行方案与多模态呈现蓝图 (Pre-flight Blueprint Scheme)》。

### Pillar 3: Human-in-the-Loop Universal Gatekeeper (通用门禁审查)
- **标准化门禁**：在发起工具拉取、沙盒命令执行或多模态渲染之前，触发门禁交互。
- **审查内容**：向人类呈现自适应方案蓝图、拟拉取的工具依赖、预计交付的多模态呈报样式，等待人类审核批准或反馈调整。

### Pillar 4: Hot-Swappable Execution & Adaptive Multimodal Presentation (解决与多模态呈报)
- **热插拔依赖挂载**：在隔离沙盒中拉取并装载所需 MCP / Skill / API，完成实际数据获取或计算。
- **自适应多模态呈报**：根据 Pillar 2 合成的蓝图，自适应输出最契合的富媒体交互结果（分镜示意图、高亮表格、数据图表、可交互 HTML 及 PPT）。
