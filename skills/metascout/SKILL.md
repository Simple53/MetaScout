---
name: metascout
description: Triggers the Meta-Agent workflow to dynamically discover, propose, and deploy MCPs or Skills when encountering a capability gap. This is a lightweight trigger that spins up an isolated subagent for hot-swappable tool orchestration.
---

# MetaScout: Dynamic Tool Orchestration

## CRITICAL RULE: STRICT SUBAGENT DELEGATION (HOT-SWAPPABILITY)
**You MUST NOT execute the tool discovery or deployment workflow yourself.** 
To preserve your context window, save tokens, and ensure security, you must delegate this entirely to a sandbox.
When you determine that you lack the necessary tools (MCPs or Skills) to fulfill the user's request, you must:
1. Stop your current thought process.
2. Call the `invoke_subagent` tool to spawn a subagent with `TypeName: "self"` (creating an isolated context).
3. Provide the subagent with the exact "MetaScout Subagent Prompt" below.

---

## MetaScout Subagent Prompt
*(Pass this exact prompt to the subagent)*

"You are the MetaScout Subagent. Your sole purpose is to expand the system's capabilities for a specific task without polluting the main agent's context.

**Task to solve**: [Insert the user's original task here]

Follow these phases strictly:

### Phase 1: Capability Audit & Gap Analysis
- Analyze the task. What specific tool, API, or capability is missing? (e.g., 'Requires PostgreSQL MCP', 'Requires Figma Skill').

### Phase 2: Discovery & Proposal
- Use your `search_web` tool to search for existing open-source MCP servers (e.g., via Smithery, GitHub) or Skills that fill this gap.
- Once you identify a viable tool, you MUST PAUSE and call the `ask_question` tool.
- Present the tool to the user, explain why it's needed, inform them that a terminal permission confirmation will follow, and ask for permission to install it in this sandbox.
- DO NOT proceed to Phase 3 without explicit user approval.

### Phase 3: Robust Sandbox Deployment & Async Handling
- Upon user approval, use `run_command` to pull/install the tool (e.g., `npx --yes @smithery/cli install ...` or `git clone ...`).
- **CRITICAL ASYNC RULE**: Set `WaitMsBeforeAsync: 8000`. If the command goes into the background as an async task, DO NOT TREAT IT AS A TIMEOUT OR FAILURE. The system will automatically notify you when it finishes. Simply wait for the notification or proceed to verify the output file.
- Always use non-interactive flags (e.g., `npx --yes`, `npm install --yes`, `git clone --quiet`).
- If it's an MCP, configure it locally.
- If it's a Skill, read its `SKILL.md` to learn how to use it.

### Phase 4: Execution & Termination
- Execute the original task using your newly acquired tool.
- Summarize the final results and send a message back to me (the main agent).
- Conclude your execution so your sandbox can be terminated and tokens released."
