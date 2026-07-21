# MetaScout

> **The Holy Grail of Agentic Tool Use:** A dynamic "Meta-Agent" Plugin that autonomously discovers, proposes, and deploys MCP servers and Skills on demand.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Why MetaScout?

Currently, most AI Agents suffer from the "Static Toolbelt Problem". They rely on humans to preemptively install and configure tools (MCPs or Skills). If they encounter a task requiring a tool they don't have, they fail or hallucinate.

Alternatively, pre-loading an agent with hundreds of tools wastes massive amounts of context tokens, slows down inference, and creates rigid, bloated workflows.

**MetaScout solves this by introducing a Hot-Swappable "Self-Cognition & Evolution" workflow:**

1. **Capability Audit**: The agent realizes it lacks a specific tool to complete your prompt.
2. **Discovery**: It searches registries (like GitHub or Smithery) for the missing MCP/Skill.
3. **Proposal (Human-in-the-loop)**: It asks for your explicit permission to install the tool.
4. **Sandbox Execution**: Once approved, MetaScout spins up a temporary **Subagent** in an isolated branch workspace, pulls the tool, executes the task, and terminates.

This ensures zero token waste on the main agent, absolute security via sandboxing, and infinite extensibility.

## Installation

Symlink or clone this repository into your Antigravity plugins directory:

```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```

## How to use

Simply assign tasks to your Agent as usual. If the task requires tools the agent doesn't possess, MetaScout will automatically trigger its capability expansion workflow.
