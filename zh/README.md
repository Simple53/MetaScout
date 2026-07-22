<p align="center">
  <img src="../assets/logo.svg" alt="MetaScout Logo" width="100%">
</p>

<p align="center">
  <strong>通用智能体 Harness 架构与自适应多模态编排协议 (v2.0)</strong>
</p>

<p align="center">
  <a href="../README.md"><img src="https://img.shields.io/badge/Language-English-blue.svg" alt="English Documentation"></a>
  <a href="../HARNESS_SPEC.md"><img src="https://img.shields.io/badge/协议规范-v2.0-brightgreen.svg" alt="Protocol Version"></a>
</p>

---

## 🌟 什么是 MetaScout？

**MetaScout** 是一套**跨平台、宿主无关 (Host-Agnostic) 的通用 Agent Harness 架构协议 (v2.0)**。它解耦了特定的 AI 引擎（完美支持 Gemini, Claude Code, OpenCode, Cursor 及自定义 CLI/API Agent 框架）。

MetaScout 拒绝死板固化的 SOP 流程与静态工具绑定，而是赋予 AI Agent 完整的 **“发现问题 — 研究问题 — 解决问题 — 展示结果”** 通用自主探究闭环。

---

## 🏛️ 四大自主探究支柱 (Four Pillars)

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      MetaScout 四大自主探究支柱架构                      │
├─────────────────────────────────────────────────────────────────────────┤
│ 1. 发现与审计 (Discovery) ──► 自适应识别意图与能力/呈现形态缺口           │
│ 2. 自主探究 (Research)   ──► 联网搜索行业最佳实践，自适应合成独一无二方案  │
│ 3. 通用门禁 (Gatekeeper) ──► 展示 Pre-flight 方案蓝图，获取人类显式授权    │
│ 4. 解决与呈报 (Execution)──► 沙盒热插拔工具挂载，多模态自适应富媒体呈现    │
└─────────────────────────────────────────────────────────────────────────┘
```

1. **发现与审计 (Problem & Capability Discovery)**：自适应解析用户任务的核心痛点，盘点完成该任务所需的工具、API 与最适切呈现形态。
2. **自主探究与方案合成 (Autonomous Research & Blueprint Synthesis)**：**拒绝套用死板模板**。主动通过网络搜索检索全网行业最佳路径，动态合成一套独一无二的《Pre-flight 执行方案与多模态呈现蓝图》。
3. **人机协作通用门禁 (Human-in-the-Loop Gatekeeper)**：在执行工具安装或高风险操作前，显式向用户展示自适应方案蓝图与呈报样式，经用户审阅批准后再推进。
4. **沙盒热插拔与多模态自适应呈报 (Hot-Swappable Execution & Adaptive Multimodal Presentation)**：在隔离沙盒中按需拉取/挂载 MCP、Skill 或 API，并根据任务领域自适应呈现富媒体结果（真实购买直达链接、可视化路线与地图、AI 分镜图与视频/GIF预览卡片、交互 HTML 网页或 PPT 报告）。

---

## 🎨 自适应多模态呈报范例 (Adaptive Presentation)

MetaScout 摒弃传统的单调纯文本报告，根据领域特征提供富媒体呈报：

- **电商/购物决策**：抓取并输出**真实直达购买链接**、规格对比表格、优惠变动与性价比卡片。
- **旅游/行程规划**：绘制**路线节点卡片、可视化路线与地图结构**、机票/酒店/交通时刻安排。
- **Vlog/视频视觉创作**：提供 **AI 视觉分镜图** (`generate_image`)、时间轴轨道结构卡片、富媒体视频/GIF 示例与音效/配色建议。
- **软件/架构研究**：生成**交互式 HTML 网页报告**、数据可视化图表与 PPT 演示文稿 (`ppt-master`)。

---

## 🚀 跨平台安装与接入

MetaScout 架构天然解耦宿主，具体接入指引详见 [ADAPTERS_GUIDE.md](../ADAPTERS_GUIDE.md)。

### 接入 Gemini / Antigravity Agent
```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```

### 接入 Claude Code / 自定义 Agent
将 [HARNESS_SPEC.md](../HARNESS_SPEC.md) 作为系统 Prompt 规则子模块注入 Agent 核心循环中。

---

## 📖 核心文档规范

- [HARNESS_SPEC.md](../HARNESS_SPEC.md) - 通用 Harness 协议规范标准 (v2.0)
- [ADAPTERS_GUIDE.md](../ADAPTERS_GUIDE.md) - 多平台 AI Agent 框架接入适配指南
- [README.md](../README.md) - 英文版 README

---

## 📄 开源许可

本项目遵循 MIT 开源许可协议。详见 `LICENSE`。
