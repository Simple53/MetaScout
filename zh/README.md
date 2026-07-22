<p align="center">
  <img src="../assets/metascout_logo.jpg" alt="MetaScout Logo" width="220" />
</p>

# MetaScout (工具星探 / 能力编排器 V2.0.0)

[English Version](../README.md) | [Release v2.0.0](https://github.com/Simple53/MetaScout/releases/tag/v2.0.0)

> **动态工具编排的终极探索：** 一个突破性的“元智能体 (Meta-Agent)”插件。当主 Agent 遇到能力短板时，自动去全网检索 MCP 或 Skill，在便携隔离环境中热插拔部署，生成高端 HTML/PPT 报告，并在完成后评估工具保留复用价值。

---

## 🌟 V2.0.0 核心特色

- **🎯 子代理交互直达 (Direct Routing)**：子智能体提案直接推送到主对话界面，无需用户手动点开子界面面板操作。
- **📦 便携隔离环境 (Zero C-Drive Pollution)**：强制使用 `uv` 隔离环境、`docker` 容器或本地工作区 `./tools/` 目录，**绝对不写入 C 盘系统全局包**或污染系统路径。
- **📊 丰富报告产出 (HTML & PPT)**：除了 Markdown 外，自动生成现代响应式 HTML 网页报告（含毛玻璃与暗黑风设计），并支持按需自动构建 PowerPoint (`.pptx`) 演示文稿。
- **♻️ 工具保留与复用机制 (Tool Retention Audit)**：沙盒销毁前主动询问用户：“该工具是否有长期保留价值？”。若确认保留，自动转存至全局插件库 (`~/.gemini/config/plugins/`) 供后续复用。
- **🎨 简约扁平 Logo 与中英文文档重构**：全线更新极简矢量风格品牌 Logo 与双语完整使用说明。

---

## 🔄 5 阶段核心工作流

1. **能力审计 (Capability Audit)**：自动盘点现有能力并锁定局部工作区。
2. **发现与直达提案 (Discovery & Direct Proposal)**：检索 Smithery/GitHub，将提案直接推送到主对话框。
3. **便携沙盒部署 (Portable Deployment)**：获得授权后，在 `uv` 或 `docker` 隔离环境中静默部署。
4. **执行与高端产出 (Execution & Rich Artifacts)**：完成任务并输出 `report.md`、`report.html` 和 `presentation.pptx`。
5. **复用评估与销毁 (Retention Audit & Teardown)**：评估工具保留价值，无缝清理沙盒，释放上下文 Token。

---

## 🚀 安装指南

将本仓库克隆至您的 Antigravity 全局插件目录中：

```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```
