# MetaScout Universal Agentic Harness Protocol Specification (v2.0)

> **Host-Agnostic, Search-Driven Autonomous Problem Solving & Multimodal Orchestration Standard for AI Agents.**

---

## 1. 概述与核心哲学

**MetaScout Harness** 是一套跨平台、宿主无关（Host-Agnostic）的通用智能体 Harness 架构标准与协议规范。

它旨在打破传统 AI Agent “死板依赖预设 SOP/静态工具” 的瓶颈，构建一个完整的 **“发现问题 — 研究问题 — 解决问题 — 展示结果”** 自主探究闭环。

```
+-----------------------------------------------------------------------------------------+
|                  MetaScout Universal Agentic Harness Protocol (v2.0)                    |
+-----------------------------------------------------------------------------------------+
|                                                                                         |
|   1. 发现问题 (Discovery)     ──►   2. 研究问题 (Autonomous Research)                   |
|      - 任务意图解析                    - 全网搜索行业最佳实践与方法论                      |
|      - 工具/API/技能缺口盘点           - 自主合成独一无二的《Pre-flight 方案蓝图》           |
|                                                                                         |
|                                         │                                               |
|                                         ▼                                               |
|   4. 解决与呈报 (Execution)   ◄──   3. 门禁审查 (Human-in-the-Loop Gatekeeper)           |
|      - 沙盒热插拔工具挂载              - 展示 Pre-flight 方案蓝图与呈报样式              |
|      - 自适应多模态结果呈现            - 获得人类显式审批授权                              |
|                                                                                         |
+-----------------------------------------------------------------------------------------+
```

---

## 2. 四大自主探究支柱 (Four Pillars)

### Pillar 1: Problem & Capability Discovery (发现与审计)
- **意图深度提取**：识别用户任务的核心目标，分析完成该任务必须交付的产出物形态（例如：是简单的回答、包含链接的购物清单、可视化路线图，还是带分镜示意图与视频卡片的剪辑指南）。
- **能力边界审计**：盘点当前环境已有的能力与缺失的工具/API/技能。

### Pillar 2: Autonomous Research & Blueprint Synthesis (研究与方案合成)
- **搜索驱动探究**：主动使用网络搜索能力（`search_web` 或宿主搜索工具），检索全网关于该特定任务的专业实施路径、最新行业规范、优秀案例格式。
- **自适应蓝图合成**：**拒绝套用死板固定模板**。将搜索获取的专业知识与用户需求相结合，动态合成一份独一无二的《Pre-flight 执行方案与多模态呈现蓝图 (Pre-flight Blueprint Scheme)》。

### Pillar 3: Human-in-the-Loop Universal Gatekeeper (通用门禁审查)
- **标准化门禁**：在发起工具拉取、沙盒命令执行或多模态渲染之前，触发门禁交互（支持 CLI 交互、GUI 弹窗、`ask_question` 或 HTTP 回调）。
- **审查内容**：向人类呈现自适应方案蓝图、拟拉取的工具依赖、预计交付的多模态呈报样式，等待人类审核批准或反馈调整。

### Pillar 4: Hot-Swappable Execution & Adaptive Multimodal Presentation (解决与多模态呈报)
- **热插拔依赖挂载**：在隔离沙盒中拉取并装载所需 MCP / Skill / API，完成实际数据获取或计算。完成后自动销毁释放资源。
- **自适应多模态呈报**：根据 Pillar 2 合成的蓝图，自适应输出最契合的富媒体交互结果。

---

## 3. 自适应多模态呈报标准 (Adaptive Multimodal Presentation Standard)

根据任务类型的不同，MetaScout 规定智能体应自主选择并渲染以下一种或多种多模态元素：

| 任务领域范畴 | 必备多模态呈报元素 (Adaptive Presentation Element) | 格式规范与交互要求 |
| :--- | :--- | :--- |
| **电商/购物决策** | 直达真实购买链接、对比规格表格、优惠与价格变动卡片 | 链接必须真实可访问，突出核心参数对照 |
| **旅游/行程规划** | 路线节点卡片、路线地图结构、酒店/机票/交通时刻表卡片 | 提供清淅的时序路线图与可视化节点标识 |
| **Vlog/视频视觉创作**| 分镜示意图 (`generate_image`)、时间轴轨结构卡片、富媒体视频/GIF预览 | 图文结合分镜解析，包含音效/配色建议 |
| **软件/架构/研究分析**| 交互式 HTML 报告、PPT 演示文稿 (`ppt-master`)、数据可视化图表 | 结构化 Markdown 结合可下载/交互组件 |

---

## 4. 方案蓝图 (Pre-flight Blueprint Scheme) 格式规范

Pre-flight 方案蓝图使用标准 JSON/YAML 或格式化 Markdown 表达，必须包含以下结构：

```json
{
  "task_id": "auto-generated-uuid",
  "domain_classification": "Video_Editing / E_Commerce / Travel_Planning / Custom",
  "research_insights": "基于全网搜索整理出的行业最佳实施方法...",
  "proposed_methodology": [
    "Step 1: 自主探索...",
    "Step 2: 工具挂载...",
    "Step 3: 自适应渲染..."
  ],
  "required_tools_and_mcps": [
    { "name": "example-mcp", "source": "Smithery/GitHub", "reason": "用于拉取某某数据" }
  ],
  "output_multimodal_blueprint": {
    "primary_format": "Interactive HTML & Multimodal Markdown",
    "rich_elements": ["generate_image分镜图", "视频/GIF预览卡片", "购买直达链接", "地图路线节点"]
  }
}
```
