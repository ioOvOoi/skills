## What it does

`grilling` 是支撑整套设计树分轮拷问的底层原语：每一轮只抛出当前**前沿（Frontier）**的全部问题（即前置依赖已全部敲定、彼此独立的问题），每道题附带推荐答案，等你拍板后再推进下一轮。

它的关键约束是**只负责“怎么问”，不决定“把结果写到哪”**：文件和状态持久化由外层驱动技能（如 [grill-with-docs](../engineering/grill-with-docs.md)）负责，而本技能本身纯粹约束提问节奏与停顿纪律。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/grilling` 触发，也会在你要求压力测试想法、理清模糊需求或使用“拷问 / grill”关键词时自动启用，并被多个工程技能直接调用。

| 场景 | 选用技能 |
| --- | --- |
| 只需要底层分轮拷问原语（或由其他技能内部调用） | `grilling` |
| 想开一场无仓库、不落盘的完整拷问会话 | [grill-me](./grill-me.md) |
| 想在仓库里边拷问边写 `GLOSSARY.md` 和 `docs/adr/` | [grill-with-docs](../engineering/grill-with-docs.md) |

## Common questions

**一整轮同时问多个问题，会不会丢失“根据上一题回答动态追问”的灵活性？**

不会，因为“前沿”的定义就是只放**彼此独立、前置都已定案**的问题。任何依赖你下一句回答才能决定的追问都不会塞进当前轮，而是留到下一轮展开。

**以前好像有个 `/batch-grill-me`，去哪了？**

分轮批量提问已经是 `grilling` 的默认行为，单独的 `/batch-grill-me` 已合并移除；如果偏爱单题节奏，可以在个人 `AGENTS.md` / `CLAUDE.md` 里写明“每次只问一题”。

**如果模型问完一轮就自问自答、甚至直接开始写代码怎么办？**

那是偏离了 `grilling` 的硬约束：每轮发问后必须停下等你作答，且不能在前沿未清空前擅自开工。遇到这种情况直接打断，要求它退回提问节点等确认。

## It's working if

- 每一轮发出的问题之间相互独立，没有出现“如果第 2 题选 A 则第 3 题如何”的嵌套依赖。
- 每个问题都给出了直白清晰的推荐选项和理由，你只需回答“全按推荐”或只改异议项即可快速推进。
- 能从代码库或配置直接查证的客观事实（如渲染器设置、依赖版本）由 Agent 自己先查完，没有反过来拿来问你。
- 提问完立刻停下等待回复，没有自顾自往下执行实现。

## Where it fits

**角色**：底层交互原语（Model-invoked Primitive）。

**相邻技能**：支撑 [grill-me](./grill-me.md)、[grill-with-docs](../engineering/grill-with-docs.md)、[triage](../engineering/triage.md)、[wayfinder](../engineering/wayfinder.md) 与 [improve-codebase-architecture](../engineering/improve-codebase-architecture.md)。总路由见 [ask-ta](../engineering/ask-ta.md)，源定义见 [SKILL.md](../../skills/productivity/grilling/SKILL.md)。
