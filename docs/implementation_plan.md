# 实施计划

## 阶段 1：工作流骨架

- 整理个人 AI 编程与学习场景。
- 定义 Research、Planner、Coder、Reviewer 四类 Agent。
- 建立任务记录模板和模型对比模板。
- 提供本地命令行骨架，用于生成任务目录。

## 阶段 2：客户端接入

- 接入 Claude Code、Cursor、Codex CLI 等开发客户端。
- 通过 OpenAI-compatible API 配置 DeepSeek、智谱和 MiMo。
- 记录不同模型在相同任务下的效果差异。

## 阶段 3：多 Agent 协作

- Planner Agent 生成阶段计划和验收标准。
- Coder Agent 根据计划执行代码生成。
- Reviewer Agent 独立审查输出风险。
- Research Agent 负责外部资料整理和上下文压缩。

## 阶段 4：复盘与路由

- 汇总任务结果、失败原因和 token 消耗。
- 建立模型选择规则。
- 将高频任务沉淀为可复用命令和提示词。

