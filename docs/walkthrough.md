# 验证说明

## 当前可验证内容

1. 仓库包含完整的个人 Agent 工作流说明。
2. `agents/` 下包含四类 Agent 角色提示词。
3. `scripts/run_workflow.py` 可以在本地生成一次任务记录目录。
4. `configs/providers.example.yaml` 提供 OpenAI-compatible API 接入示例，但不包含任何真实密钥。

## 本地运行方式

```bash
python scripts/run_workflow.py --task "debug-python-script"
```

运行后会在 `runs/` 目录下生成任务记录文件，用于后续填写输入、模型、结果和复盘。

## 当前限制

项目仍处于半成品阶段，尚未实现完整的自动模型调用和多 Agent 编排。现阶段主要用于展示工作流设计、角色边界和后续接入 MiMo Token Plan 的测试方向。

