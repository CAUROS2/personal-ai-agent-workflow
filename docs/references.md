# 公开项目与工作流参考

本项目没有直接复制以下项目的代码，只参考它们在 Agent 工作流设计上的公开思路，用于规划个人 AI 编程与学习自动化流程。

## 参考方向

- FLOW Methodology：强调 Session、Agent-slot、Gate 这些人机协作节点，适合借鉴到个人开发任务的阶段划分。
- claude-workflow：提供 Claude Code 多 Agent 编排思路，可参考其角色化 Agent 的组织方式。
- GitHub Agentic Workflows：Research、Plan、Assign、Ops 的流程适合拆解为研究、规划、执行和验收四个阶段。
- AG2 / AutoGen：说明多 Agent 对话、工具调用和 human-in-the-loop 在开源生态中已经是常见模式。
- Coding Agents Matrix：适合作为后续比较 Claude Code、Cursor、Codex、Cline、OpenCode 等客户端能力的参考表。

## 本项目的取舍

现阶段先保持轻量，不直接引入复杂框架。原因是个人工作流更需要可控、可验证和成本可管理，而不是一开始就追求完全自动化。后续如果 MiMo Token Plan 支持稳定的 OpenAI-compatible API 调用，再逐步加入自动模型调用、多 Agent 路由和任务复盘统计。

