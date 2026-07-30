<p align="center">
  <img src="../assets/logo.svg" alt="MetaScout Logo" width="100%">
</p>

<p align="center">
  <strong>通用智能体 Harness 架构与自适应多模态编排协议 (v2.0)</strong>
</p>

<p align="center">
  <a href="../README.md"><img src="https://img.shields.io/badge/Language-English-blue.svg" alt="English Documentation"></a>
  <a href="../LICENSE"><img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg" alt="License: Apache 2.0"></a>
  <a href="../HARNESS_SPEC.md"><img src="https://img.shields.io/badge/协议规范-v2.4_Superset-brightgreen.svg" alt="Protocol Version"></a>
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

1. **发现与审计 (Problem & Capability Discovery)**：捕捉显式技能触发词（"how do I do X", "find a skill"）、隐式能力/多模态缺口，并检索 `memories/` 目录复用过往成功经验。
2. **自主探究与 Quality Guard (Autonomous Research & Quality Guard)**：按 `PATH -> skills.sh -> Smithery -> npm/uv/GitHub` 顺序探究，评估质量安全，自合成《Pre-flight 方案蓝图》。
3. **双模人机门禁与防逃逸 (Dual-Mode Gatekeeper & Anti-Escape)**：支持 GUI 弹窗交互 (`ask_question`) 与 CLI 文本硬停顿 (Turn-Halt，如 OpenCode)，严格禁止未经明确同意的自动假定授权。
4. **`uv` 隔离执行、链接校验与视觉 QA (Execution, Verification & QA)**：强制使用 `uv venv` 隔离虚拟环境，所有外部链接进行双源真实性交叉比对（零猜测），并在富媒体交付前执行排版视觉 QA。
5. **经验蒸馏与自适应进化 (Experience Distillation)**：对顺利完成的任务进行多维评分，将高分工作流提炼为轻量级 Subskill 卡片固化至 `memories/`。

---

## 🚀 跨平台安装与接入

MetaScout 宿主无关，支持通过一句话 Prompt 注入或标准 `npx` 命令行瞬间挂载至任何 AI Agent 或开发环境：

### 方式一：一句话 Prompt 零配置安装
在任意 Agent（如 Cursor, Claude Code, ChatGPT, Grok, Aider 等）的对话框或配置文件中粘贴以下单行指令：

> **“请读取并严格遵循 MetaScout Harness 协议规范：`https://raw.githubusercontent.com/Simple53/MetaScout/main/skills/metascout/SKILL.md`”**

### 方式二：`npx` 技能生态命令行安装
通过 `skills.sh` 或标准 npm 插件生态直接挂载 MetaScout：

```bash
npx skills add https://github.com/Simple53/MetaScout
```

## 📖 核心文档规范

- [HARNESS_SPEC.md](../HARNESS_SPEC.md) - 通用 Harness 协议规范标准 (v2.0 Superset)
- [ADAPTERS_GUIDE.md](../ADAPTERS_GUIDE.md) - 多平台 AI Agent 框架接入适配指南
- [README.md](../README.md) - 英文版 README

---

## 📄 开源许可

本项目遵循 Apache License 2.0 开源许可协议。详见 `LICENSE`。
