<p align="center">
  <img src="../assets/logo.svg" alt="MetaScout Logo" width="100%">
</p>

<p align="center">
  <strong>通用智能体 Harness 架构与自适应多模态编排协议 (v2.0)</strong>
</p>

<p align="center">
  <a href="../README.md"><img src="https://img.shields.io/badge/Language-English-blue.svg" alt="English Documentation"></a>
  <a href="../HARNESS_SPEC.md"><img src="https://img.shields.io/badge/协议规范-v2.0_Superset-brightgreen.svg" alt="Protocol Version"></a>
</p>

---

## 🌟 什么是 MetaScout？

**MetaScout** 是一套**跨平台、宿主无关 (Host-Agnostic) 的通用 Agent Harness 架构协议 (v2.0)**。它是传统 Agent 包管理工具（如 Vercel Labs 的 `find-skills`）的**完全包含与功能扩展集 (Superset)**。

传统工具仅能查找与安装静态技能包，而 MetaScout 则在此基础上升级为包含**“发现问题 ➔ 搜索探究与质量安全 Guard ➔ 人类预检门禁 ➔ 沙盒热插拔与自适应多模态呈报”**的全流程通用自主探究体系。

---

## ⚔️ MetaScout 与 `find-skills` 功能对比 (Superset 对比矩阵)

| 功能 / 维度 | `find-skills` (Vercel Labs) | MetaScout Protocol (v2.0) |
| :--- | :--- | :--- |
| **开放生态索引接入** | `skills.sh` 索引库 (`npx skills find/add`) | ✅ 完全兼容并整合 (`skills.sh`, Smithery, GitHub, 全网搜索) |
| **质量与安全防线** | 需人工识别 Stars 与 Audits 结果 | ✅ 自动化质量与安全过滤 (Installs ≥ 1K, 官方/权威提供商优先) |
| **方法论自合成能力** | ❌ 仅限已有的静态 Skill 包 | ✅ **搜索驱动的方法论与独一无二方案自合成** |
| **人类审查门禁** | ❌ 直接安装，无 Pre-flight 方案预检 | ✅ **Pre-flight 方案蓝图门禁审查 (Gatekeeper)** |
| **环境卫生与生命周期** | ❌ 静态安装，污染主环境 | ✅ **沙盒隔离挂载 + 用完即毁 (零 Token 浪费)** |
| **自适应多模态呈报** | 单调纯文本 / Markdown | ✅ **富媒体呈现** (直达购买链接、路线地图、AI分镜图、HTML/PPT) |

---

## 🏛️ 四大自主探究支柱 (Four Pillars)

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      MetaScout 四大自主探究支柱架构                      │
├─────────────────────────────────────────────────────────────────────────┤
│ 1. 发现与审计 (Discovery) ──► 捕捉启发式 Trigger ("how do I do X")      │
│ 2. 自主探究与 Guard     ──► 检索 skills.sh/Smithery/GitHub + 质量安全过滤 │
│ 3. 通用门禁 (Gatekeeper) ──► 展示 Pre-flight 方案蓝图，获取人类显式授权    │
│ 4. 解决与呈报 (Execution)──► 沙盒热插拔工具挂载，多模态自适应富媒体呈现    │
└─────────────────────────────────────────────────────────────────────────┘
```

1. **发现与审计 (Problem & Capability Discovery)**：捕捉显式技能触发词（"how do I do X", "find a skill"）与隐式能力/多模态缺口。
2. **自主探究与 Quality Guard (Autonomous Research & Quality Guard)**：检索 `skills.sh`、Smithery、GitHub 及全网知识。应用 Quality & Security Guard（优先官方/高 Star 依赖），自合成独一无二的《Pre-flight 方案蓝图》。
3. **人机协作通用门禁 (Human-in-the-Loop Gatekeeper)**：在执行安装或操作前，显式向用户展示方案蓝图与安全指标，经用户审阅批准后再推进。
4. **沙盒热插拔与多模态自适应呈报 (Hot-Swappable Execution & Adaptive Presentation)**：在隔离沙盒中按需挂载工具，并根据任务领域自适应呈现富媒体结果（真实购买直达链接、可视化路线地图、AI 分镜图、交互 HTML 网页或 PPT 报告）。

---

## 🚀 跨平台安装与接入

MetaScout 本质上是一套**基于 Prompt（提示词）的架构协议**，这意味着它完全宿主无关，可以通过简单的文本注入“安装”到任何主流的大模型 Agent 中。

### 方法一：通用 Prompt 注入安装（适用于所有主流 Agent）
你可以将 MetaScout Harness 瞬间注入到 **Cursor, Claude Code, ChatGPT, Grok 或 Aider** 中：
1. 打开你所用 Agent 的自定义指令、System Prompt 或全局规则文件（例如：`.cursorrules`, `claude.md`, 或 Custom GPT 的指令配置）。
2. 将 [`skills/metascout/SKILL.md`](../skills/metascout/SKILL.md) 文件的全部内容复制并粘贴进去。
3. 你的 Agent 现已成功升级为 MetaScout v2.2 架构，在执行任何复杂任务时将严格遵循“五大自主探究支柱”。

### 方法二：Gemini / Antigravity Agent (插件模式)
如果你使用的是原生支持 Antigravity 插件架构的环境：
```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```
*(其他平台的具体适配器说明详见 [ADAPTERS_GUIDE.md](../ADAPTERS_GUIDE.md))*

## 📖 核心文档规范

- [HARNESS_SPEC.md](../HARNESS_SPEC.md) - 通用 Harness 协议规范标准 (v2.0 Superset)
- [ADAPTERS_GUIDE.md](../ADAPTERS_GUIDE.md) - 多平台 AI Agent 框架接入适配指南
- [README.md](../README.md) - 英文版 README

---

## 📄 开源许可

本项目遵循 MIT 开源许可协议。详见 `LICENSE`。
