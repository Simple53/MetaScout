<p align="center">
  <img src="assets/logo.svg" alt="MetaScout Logo" width="100%">
</p>

<p align="center">
  <strong>Universal Agentic Harness Protocol & Multimodal Orchestration Standard (v2.2)</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <a href="zh/README.md"><img src="https://img.shields.io/badge/文档-中文版-blue.svg" alt="Chinese Documentation"></a>
  <a href="HARNESS_SPEC.md"><img src="https://img.shields.io/badge/Protocol-v2.2_Superset-brightgreen.svg" alt="Protocol Version"></a>
</p>

---

## 🌟 What is MetaScout?

**MetaScout** is a **Host-Agnostic Universal Agentic Harness Protocol (v2.2)**. It serves as a **Superset of traditional Agent Package Managers** (such as Vercel Labs' `find-skills`).

While traditional tools only search and install static skill packages, MetaScout provides a complete autonomous problem-solving loop: **Pre-Plan Confirmation ➔ Search-Driven Autonomous Research & Quality Guard ➔ Human-in-the-Loop Pre-flight Review ➔ Hot-Swappable Execution & Adaptive Multimodal Presentation ➔ Experience Distillation**.

---

## ⚔️ MetaScout vs `find-skills` (Superset Comparison)

| Feature / Dimension | `find-skills` (Vercel Labs) | MetaScout Protocol (v2.0) |
| :--- | :--- | :--- |
| **Open Ecosystem Index** | `skills.sh` CLI (`npx skills find/add`) | ✅ Integrated (`skills.sh`, Smithery, GitHub, Web Search) |
| **Quality & Security Guard** | Manual Stars / Audits check | ✅ Automated Quality & Security Filtering (Installs ≥ 1K, Verified Authors) |
| **Methodology Synthesis** | ❌ Limited to existing static skill packages | ✅ **Search-Driven Autonomous Methodology Synthesis** |
| **Human-in-the-Loop Review**| ❌ Direct installation without pre-flight plan | ✅ **Pre-flight Blueprint Gatekeeper Review** |
| **Environment Hygiene** | ❌ Permanent package pollution | ✅ **Sandboxed Hot-Mounting & Self-Destruct** |
| **Adaptive Output** | Monochromatic Text / Markdown | ✅ **Multimodal Rich Media** (Direct Purchase Links, Map Nodes, Storyboards, HTML/PPT) |

---

## 🏛️ Architecture Philosophy (Three-Tier Protocol)

MetaScout addresses the critical dilemma in modern LLM Agent design: **Context Bloat vs. Handoff Loss**. When an agent tries to manage too many tools, its reasoning degrades. If we use permanent subagents, implicit context is lost during handoffs.

MetaScout solves this by adopting a **Three-Tier Constitutional Architecture**:
1. **Strategic Layer (Main Agent as Route Generator)**: The main agent NEVER executes tool installation or dirty work. It stays pristine, acts as a "Meta Brain", parses the goal, and synthesizes a **Pre-flight Blueprint (DAG)**.
2. **Tactical Layer (JIT Registry & Gatekeeper)**: Instead of loading tools into prompt, tools are searched Just-In-Time from registries (`skills.sh`/Smithery). The user acts as the Gatekeeper to approve the Blueprint.
3. **Execution Layer (Disposable Sandbox Subagents)**: Executing the blueprint is offloaded to a temporary subagent that runs the tools and performs **Visual QA/Self-Verification**. Once done, it passes back clean, final artifacts and self-destructs, eliminating handoff loss while protecting the main context window.

---

## 🏛️ The Five Pillars Lifecycle

```
                               ┌───────────────────────────┐
                               │ 0. Pre-Research Plan &    │
                               │ 1. Capability Discovery   │
                               └─────────────┬─────────────┘
                                             │
                                             ▼
                               ┌───────────────────────────┐
                               │ 2. Explore → Evaluate →   │
                               │    Execute Blueprint      │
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
                               │ 4. Hot-Swappable Sandbox  │
                               │    Execution & Visual QA  │
                               └─────────────┬─────────────┘
                                             │
                                             ▼
                               ┌───────────────────────────┐
                               │ 5. Experience Distillation│
                               │    & Subskill Saving      │
                               └───────────────────────────┘
```

1. **Pre-Plan & Discovery**: Shows research strategy before searching. Checks memory for past subskills and audits capability gaps.
2. **Explore & Evaluate**: Prioritized JIT search (PATH -> skills.sh -> Smithery -> GitHub). Synthesizes a Blueprint comparing tool candidates.
3. **Gatekeeper Review**: Presents the Blueprint to the user for explicit authorization.
4. **Execution & QA**: Hot-mounts tools in a sandbox. Enforces Visual QA (e.g. converting PPT to images to check for text overflow) before adaptive multimodal delivery (file:// paths).
5. **Experience Distillation**: After successful execution, the agent self-scores. High-scoring DAGs and methodology notes are saved as lightweight "Subskill Blueprints" in `memories/` for future reuse, preventing token waste on repeated tool-chaining.

---

## 🚀 Installation & Integration

MetaScout is fundamentally a **Prompt-based Protocol**, which means it is host-agnostic and can be installed into *any* mainstream AI Agent without requiring complex plugins.

### Method 1: Universal Prompt Installation (For ANY Agent)
You can inject the MetaScout Harness into tools like **Cursor, Claude Code, ChatGPT, Grok, or Aider** instantly:
1. Open your agent's custom instructions, system prompt, or rule file (e.g., `.cursorrules`, `claude.md`, or Custom GPT instructions).
2. Copy the entire contents of [`skills/metascout/SKILL.md`](skills/metascout/SKILL.md) and paste it into the file.
3. Your agent is now upgraded with the MetaScout v2.2 Harness Protocol and will strictly follow the Five Pillars for any autonomous task.

### Method 2: Gemini / Antigravity Agent (Plugin Mode)
If you are using an environment that supports Antigravity plugins:
```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```
*(Refer to [ADAPTERS_GUIDE.md](ADAPTERS_GUIDE.md) for detailed platform-specific adapters).*

---

## 📖 Specifications & Guides

- [HARNESS_SPEC.md](HARNESS_SPEC.md) - Universal Protocol Specification (v2.0 Superset)
- [ADAPTERS_GUIDE.md](ADAPTERS_GUIDE.md) - Multi-Agent Framework Integration Guide
- [zh/README.md](zh/README.md) - 中文说明文档

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for details.
