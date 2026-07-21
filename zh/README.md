# MetaScout (工具星探 / 能力拓展器)

[English Version](../README.md)

> **动态工具编排的探索：** 这是一个突破性的“元智能体 (Meta-Agent)”插件。它的唯一职责是：当主 Agent 发现自己能力不足时，自动去全网寻找缺失的 MCP (Model Context Protocol) 或 Skill，向人类申请权限后，在沙盒中热插拔执行，完成后销毁。

## 项目初衷与核心定位

目前的 AI Agent 普遍存在一个痛点：**工具配置是静态的。**
你需要提前给它装好所有可能用到的工具。这会导致两个严重问题：
1. **Token 严重浪费与死板**：挂载大量不相关的工具会极大消耗 System Prompt 的上下文，导致大模型变笨、变慢。
2. **能力边界受限**：遇到没见过的任务，Agent 只能选择“放弃”或者“胡编乱造（幻觉）”。

**MetaScout 采用“热插拔 (Hot-swappable)”架构解决此问题：**

* **主 Agent 保持极度轻量**：主系统不挂载任何冗余的特定领域工具。
* **按需加载 (On-Demand)**：当遇到类似“请帮我分析本地 SQLite 数据库”的任务，且主 Agent 发现自己不会 SQL 时，它会唤醒 MetaScout。
* **沙盒隔离 (Sandbox)**：MetaScout 是一个短暂存在的**子智能体 (Subagent)**。它去搜索 SQLite MCP，向你申请拉取权限。获得批准后，它在一个完全隔离的分支环境里挂载新工具、完成数据库分析，然后将结果汇报给主系统，最后**自我销毁，释放 Token**。

## 核心工作流

1. **自我认知 (Capability Audit)**：盘点现有能力，发现“能力缺口”。
2. **发现与提案 (Discovery & Proposal)**：检索史密斯 (Smithery) 等 MCP 注册中心，弹出申请框要求人类授权。
3. **拉取与沙盒挂载 (Pull & Mount)**：在隔离的 Subagent 中下载并挂载工具。
4. **执行与销毁 (Execution)**：完成任务，结束生命周期，主系统环境不受污染。

## 安装方式

将本仓库克隆或软链接到您的 Antigravity 全局插件目录中：

```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```
