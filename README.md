# Personal AI Agent Workflow

个人 AI 编程与学习自动化 Agent 工作流实验。

这个仓库记录一个仍在开发中的个人工作流：把 ChatGPT、Claude、DeepSeek、智谱开放平台以及后续计划接入的 MiMo 模型，统一放到「需求拆解、资料整理、代码生成、Bug 定位、模型对比、复盘沉淀」这一套连续流程里。

> 状态：半成品 / Work in progress。当前重点是工作流设计、角色提示词、任务模板和模型评测记录；还没有做成完整 SaaS 或线上产品。

## 为什么做

个人高频使用 AI 时，经常遇到几个问题：

- 单轮问答很难保留项目背景，复杂任务容易在多轮对话中失焦。
- 编程任务不只是生成代码，还需要理解需求、定位错误、验证结果和复盘。
- 不同模型在长上下文、多轮推理、中文资料总结、代码生成和工具调用上的表现差异明显。
- 付费模型和 API 都有成本，需要记录哪些任务适合用高能力模型，哪些任务适合用低成本模型。

## 当前流程

```mermaid
flowchart LR
    A[输入需求或资料] --> B[Research Agent 总结背景]
    B --> C[Planner Agent 拆解任务]
    C --> D[Coder Agent 生成代码或操作步骤]
    D --> E[本地验证与日志记录]
    E --> F[Reviewer Agent 审查风险]
    F --> G[沉淀模板和模型对比]
```

## 当前已完成

- `agents/`：四类 Agent 的提示词草案。
- `docs/workflow.md`：核心工作流说明。
- `docs/model-evaluation.md`：模型对比记录模板。
- `examples/session-template.md`：一次 AI 编程任务的记录模板。
- `scripts/run_workflow.py`：本地命令行骨架，用于生成任务目录和记录文件。
- `configs/providers.example.yaml`：OpenAI-compatible API 客户端配置示例。

## 后续计划

- 接入 Claude Code、Cursor、Codex CLI 等开发客户端。
- 支持 OpenAI-compatible API 配置，便于接入 MiMo、DeepSeek、智谱等模型。
- 增加 Planner / Coder / Reviewer / Research 的多 Agent 协作流程。
- 记录长上下文任务的 token 消耗、输出质量、失败原因和模型选择经验。
- 增加简单的 CLI 命令，例如 `plan`、`code`、`review`、`summarize`。

## 证据边界

这是个人真实使用场景下的工作流仓库，不声称公司落地、用户数量、收入或线上产品。付费记录、API 充值记录等敏感证明不会上传到 GitHub，只在申请表证明材料中单独提交截图。

