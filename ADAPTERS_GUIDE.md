# MetaScout Host-Agnostic Adapters Guide

> **指南：如何在不同 AI 框架与智能体引擎中部署与接入 MetaScout Harness 架构协议。**

---

## 1. 适配原理 (Architecture Decoupling)

MetaScout Harness 的核心是协议与理念（"发现-研究-门禁-解决&呈报" 闭环），不依赖任何特定 AI 引擎的私有 API。只要 Agent 引擎具备 **能力检测、网络搜索、交互式确认与文件/工具挂载** 能力，即可实现适配。

---

## 2. Gemini / Antigravity 平台适配

### 挂载方式：
通过插件或技能软链接挂载至全局插件目录：
```bash
git clone https://github.com/Simple53/MetaScout.git ~/.gemini/config/plugins/MetaScout
```

### 映射关系：
- **发现与研究 (Discovery & Research)**：调用引擎内置 `search_web` 与 `invoke_subagent` (TypeName: "self") 构建沙盒隔离探究 context。
- **门禁审查 (Gatekeeper)**：调用 `ask_question` 或弹出确认框向用户展示 Pre-flight 方案蓝图。
- **解决与呈报 (Execution & Presentation)**：沙盒内调用 `run_command` 拉取 MCP/Skill，图像生成联动 `generate_image`，报告呈现结合 Artifacts。

---

## 3. Claude Code / Anthropic Agent 平台适配

### 挂载方式：
在项目的 `CLAUDE.md` 或全避技能库中包含 `SKILL.md` 指令：

### 映射关系：
- **发现与研究 (Discovery & Research)**：使用 Claude Code 的 `WebSearch` / `Bash` 探索工具库与网络范例。
- **门禁审查 (Gatekeeper)**：在控制台/终端显示 Pre-flight 方案蓝图并触发 `AskUser` / Terminal Prompt 拦截。
- **解决与呈报 (Execution & Presentation)**：在子进程中拉取外部 npm/git 工具，输出 HTML 或可视化图文 Markdown。

---

## 4. OpenCode / Custom CLI Agent 适配

### 挂载方式：
将 `HARNESS_SPEC.md` 作为系统提示词（System Prompt）的子模块注入 Agent 核心运行循环。

### 统一 API 回调层：
```python
# 伪代码：通用 Agent 循环接入 MetaScout Harness
class MetaScoutHarnessAdapter:
    def on_task_received(self, user_prompt):
        # Pillar 1 & 2: 探究并合成蓝图
        blueprint = self.autonomous_research_and_plan(user_prompt)
        
        # Pillar 3: 触发通用门禁
        approved = self.trigger_gatekeeper(blueprint)
        if not approved:
            return "Task paused by user."
            
        # Pillar 4: 执行与自适应渲染
        results = self.execute_in_sandbox(blueprint)
        return self.render_adaptive_multimodal(results)
```
