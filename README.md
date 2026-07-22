<p align="center">
  <img src="assets/logo.svg" alt="MetaScout Logo" width="100%">
</p>

<p align="center">
  <strong>Universal Agentic Harness & Adaptive Multimodal Orchestration Protocol</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <a href="zh/README.md"><img src="https://img.shields.io/badge/文档-中文版-blue.svg" alt="Chinese Documentation"></a>
  <a href="HARNESS_SPEC.md"><img src="https://img.shields.io/badge/Protocol-v2.0-brightgreen.svg" alt="Protocol Version"></a>
</p>

---

## 🌟 What is MetaScout?

**MetaScout** is a **Host-Agnostic Universal Agentic Harness Architecture Protocol (v2.0)** designed for AI Agents across platforms (Gemini, Claude Code, OpenCode, Cursor, and custom CLI/API Agent frameworks).

Rather than relying on rigid, pre-defined SOP templates or static toolsets, MetaScout empowers AI Agents to execute an autonomous problem-solving loop: **Problem Discovery ➔ Autonomous Research ➔ Human-in-the-Loop Review ➔ Hot-Swappable Execution & Adaptive Multimodal Presentation**.

---

## 🏛️ The Four Pillars Architecture

```
                               ┌───────────────────────────┐
                               │ 1. Problem & Capability   │
                               │    Discovery              │
                               └─────────────┬─────────────┘
                                             │
                                             ▼
                               ┌───────────────────────────┐
                               │ 2. Search-Driven          │
                               │    Autonomous Research    │
                               └─────────────┬─────────────┘
                                             │
                                             ▼
                               ┌───────────────────────────┐
                               │ 3. Human-in-the-Loop      │
                               │    Pre-flight Gatekeeper  │
                               └─────────────┬─────────────┘
                                             │
                                             ▼
                               ┌───────────────────────────┐
                               │ 4. Hot-Swappable Execution│
                               │    & Adaptive Multimodal  │
                               └───────────────────────────┘
```

1. **Problem & Capability Discovery Protocol**: Automatically analyzes task intent, pinpoints core user pain points, and audits missing tools or capabilities.
2. **Search-Driven Autonomous Research Engine**: Searches the web for industry-standard methodologies and dynamically synthesizes a **unique, one-of-a-kind Pre-flight Execution & Multimodal Presentation Blueprint**.
3. **Human-in-the-Loop Universal Gatekeeper**: Presents the synthesized Blueprint to the user for explicit review and authorization before taking destructive or tool-mounting actions.
4. **Hot-Swappable Execution & Adaptive Multimodal Presentation**: Mounts necessary tools/MCPs in an isolated sandbox, executes the task, and renders rich, adaptive outputs (real shopping links, route map nodes, AI storyboard images, interactive HTML/PPT).

---

## 🎨 Adaptive Multimodal Output Examples

MetaScout rejects monochrome text-only reports, dynamically adapting output modalities based on domain needs:

- **E-Commerce & Shopping**: Direct, real-world purchase links, spec comparison tables, and coupon/pricing cards.
- **Travel & Itinerary**: Route node cards, interactive route map layouts, flight/hotel/transit schedules.
- **Vlog & Video Production**: Visual storyboards (via `generate_image`), timeline track cards, embedded video/GIF previews.
- **Research & Engineering**: Interactive HTML web applications, data charts, and PowerPoint presentations (`ppt-master`).

---

## 🚀 Installation & Integration

MetaScout is platform-independent. Refer to [ADAPTERS_GUIDE.md](ADAPTERS_GUIDE.md) for platform-specific setup.

### Gemini / Antigravity Agent
```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```

### Claude Code / Custom CLI Agents
Include [HARNESS_SPEC.md](HARNESS_SPEC.md) into your System Prompt or Agent Skill Library.

---

## 📖 Specifications & Guides

- [HARNESS_SPEC.md](HARNESS_SPEC.md) - Universal Protocol Specification (v2.0)
- [ADAPTERS_GUIDE.md](ADAPTERS_GUIDE.md) - Multi-Agent Framework Integration Guide
- [zh/README.md](zh/README.md) - 中文说明文档

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for details.
