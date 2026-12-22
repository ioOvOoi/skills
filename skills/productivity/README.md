# Productivity (通用设计与跨工种协作效率)

不绑定具体代码的通用思考、交接、问卷与渐进学习工具，全面适配技术美术日常协作语境。

## User-invoked（用户主动调用）

仅在你显式输入命令时运行（Claude Code: `disable-model-invocation: true`; Codex: `agents/openai.yaml` 中 `policy.allow_implicit_invocation: false`）。

- **[grill-me](./grill-me/SKILL.md)**: 无仓库状态下的纯粹设计树深度拷问，直到把方案的每条分支全部想透。
- **[handoff](./handoff/SKILL.md)**: 将当前对话浓缩为临时目录中的便携交接单，方便在 DCC 仓库、引擎工程或不同 Agent 间无缝接力。
- **[teach](./teach/SKILL.md)**: 将当前目录作为跨会话的状态化私教工作区，系统攻克图形学、Shader 数学、引擎渲染架构或 Houdini VEX。
- **[to-questionnaire](./to-questionnaire/SKILL.md)**: 当关键决策卡在主美、渲染主程或策划手里时，生成一份发给对方填写的精简 Markdown 决策问卷。
- **[wait-what](./wait-what/SKILL.md)**: 一旦某条消息没看懂立刻喊停，结合项目 `GLOSSARY.md` 用最直白的工程大白话重新解释。

## Model-invoked（模型自动 / 手动皆可调用）

- **[grilling](./grilling/SKILL.md)**: 支撑 `grill-me`、`grill-with-docs`、`triage`、`wayfinder` 与 `improve-codebase-architecture` 的设计树分轮拷问原语。
- **[writing-for-agents](./writing-for-agents/SKILL.md)**: 编写与打磨 `SKILL.md`、`AGENTS.md` / `CLAUDE.md` 及上下文指针的方法论。
