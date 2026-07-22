<p align="center">
  <img src="assets/metascout_logo.jpg" alt="MetaScout Agent Harness Logo" width="220" />
</p>

# MetaScout Agent Harness (V2.1.0)

> **Standard AI Agent Harness Architecture:** An advanced runtime encapsulation, environment isolation, tool hot-swapping, safety routing, and multi-format deliverable harness for LLM Agents.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Release: v2.1.0](https://img.shields.io/badge/Release-v2.1.0-blue.svg)](https://github.com/Simple53/MetaScout/releases/tag/v2.1.0)
[中文说明文档](zh/README.md)

---

## 🏛️ What is an Agent Harness?

In modern AI engineering, an **Agent Harness** serves as the critical wrapper, control frame, and runtime telemetry layer surrounding an AI model.

- **The LLM** is the intelligence engine.
- **The Harness** is the safety belt, pedals, sandbox environment, tool-docking mechanism, and verification layer that turns raw model inference into a robust, safe, enterprise-grade execution system.

MetaScout V2.1.0 implements a **Standard 5-Layer Agent Harness Architecture**:

```text
 +-----------------------------------------------------------------------------+
 |                         MetaScout Agent Harness V2.1.0                      |
 |                                                                             |
 |  [ User Prompt ] ---> ( Main Agent )                                         |
 |                            |                                                |
 |                            v                                                |
 |  +-----------------------------------------------------------------------+  |
 |  | Layer 1: Dynamic Tool Docking Harness                                 |  |
 |  | - Capability Audit & On-Demand MCP/Skill Discovery                    |  |
 |  +-----------------------------------------------------------------------+  |
 |                            |                                                |
 |                            v                                                |
 |  +-----------------------------------------------------------------------+  |
 |  | Layer 2: Human-in-the-Loop & Direct Prompt Routing Harness            |  |
 |  | - Intercepts Proposals & Routes Confirmations to Main Context         |  |
 |  +-----------------------------------------------------------------------+  |
 |                            |                                                |
 |                            v                                                |
 |  +-----------------------------------------------------------------------+  |
 |  | Layer 3: Sandbox & Environment Lifecycle Harness                      |  |
 |  | - Portable Runtimes (`uv` / `docker` / local `./.venv`)               |  |
 |  | - Zero C: Drive or Global Site-Packages Pollution                     |  |
 |  +-----------------------------------------------------------------------+  |
 |                            |                                                |
 |                            v                                                |
 |  +-----------------------------------------------------------------------+  |
 |  | Layer 4: Verification & Multi-Format Deliverable Harness              |  |
 |  | - Produces `report.md`, Responsive `report.html`, and `slides.pptx`   |  |
 |  +-----------------------------------------------------------------------+  |
 |                            |                                                |
 |                            v                                                |
 |  +-----------------------------------------------------------------------+  |
 |  | Layer 5: Tool Retention & Persistence Memory Harness                  |  |
 |  | - Prompts for Tool Retention to `~/.gemini/config/plugins/`           |  |
 |  | - Clean Teardown & Context Token Release                              |  |
 |  +-----------------------------------------------------------------------+  |
 +-----------------------------------------------------------------------------+
```

---

## ⚡ Comparison: Raw LLM vs. LLM + MetaScout Harness

| Feature Dimension | Raw LLM / Static Agent | LLM + MetaScout Harness V2.1.0 |
| :--- | :--- | :--- |
| **Tool Loading** | Pre-loads hundreds of tools into context (Massive Token Waste) | **Dynamic Hot-Swapping** (Zero context bloat, loads on-demand) |
| **Environment Safety** | Modifies global C: drive / system packages directly | **Portable Sandbox Harness** (Enforces `uv`, `docker`, or `./.venv`) |
| **Execution Control** | Uncontrolled background execution or rigid CLI locks | **Direct Prompt Routing** (Safety confirmations routed to main chat) |
| **Deliverable Quality** | Outputs raw plain text or basic markdown | **Multi-Format Deliverables** (`report.md`, `report.html`, `slides.pptx`) |
| **Tool Persistence** | Tools discarded permanently after session ends | **Retention Audit** (Prompts user to persist high-value tools globally) |

---

## 🚀 Installation

Clone this repository into your Antigravity plugins directory:

```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```

## 📖 Usage

Assign tasks to your Agent as usual. When a capability gap is detected, MetaScout Agent Harness will automatically wrap the task execution into its isolated, multi-layered harness workflow.
