<p align="center">
  <img src="assets/metascout_logo.jpg" alt="MetaScout Logo" width="220" />
</p>

# MetaScout V2.0.0

> **The Holy Grail of Agentic Tool Use:** A dynamic "Meta-Agent" Plugin that autonomously discovers, proposes, and deploys MCP servers and Skills on demand with zero context pollution, portable environments, rich HTML/PPT outputs, and tool retention audit.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Release: v2.0.0](https://img.shields.io/badge/Release-v2.0.0-blue.svg)](https://github.com/Simple53/MetaScout/releases/tag/v2.0.0)
[中文说明文档](zh/README.md)

---

## 🌟 V2.0.0 Major Features

- **🎯 Direct Prompt Routing**: Subagents route proposal prompts directly into the main agent context without requiring manual tab/modal navigation.
- **📦 Portable & Non-Polluting Environments**: Strict enforcement of isolated runtimes (`uv`, `docker`, or local workspace `./.venv` / `./tools`). ZERO C: drive or global site-packages pollution.
- **📊 Rich Artifact Outputs (HTML & PPT)**: Automatically outputs high-end, responsive web reports (`report.html` with glassmorphism design) and PowerPoint presentations (`presentation.pptx` via `uv` / `python-pptx`) alongside Markdown.
- **♻️ Tool Retention & Reuse Protocol**: Before tearing down a sandbox, MetaScout asks if the installed tool has long-term value. If approved, it registers the tool into `~/.gemini/config/plugins/` for persistent future reuse.
- **🎨 Minimal Flat Logo & Refactored Docs**: Updated brand identity featuring a minimalist flat vector logo and comprehensive bilingual documentation.

---

## 🚀 How MetaScout Works

1. **Capability Audit**: The main agent identifies a missing tool/skill and triggers MetaScout.
2. **Subagent Delegation**: A temporary, hot-swappable **Subagent** spins up in an isolated workspace.
3. **Discovery & Proposal**: MetaScout searches registries (Smithery, GitHub) and routes a clear proposal directly to the main conversation window.
4. **Portable Deployment**: Upon approval, tools are deployed strictly inside isolated portable runtimes (`uv`/`docker`).
5. **Execution & Rich Deliverables**: Task runs and outputs `report.md`, `report.html`, and `presentation.pptx`.
6. **Retention Audit & Cleanup**: Asks user if the tool should be saved permanently before terminating to release tokens.

---

## ⚙️ Installation

Clone this repository into your Antigravity plugins directory:

```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```

## 📖 Usage

Assign tasks to your Agent as usual. If a tool is missing, MetaScout will automatically trigger its capability expansion workflow.
