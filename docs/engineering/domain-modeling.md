## What it does

`domain-modeling` 负责在对话中主动打磨游戏与 TA 项目的领域语言和关键架构决策：挑出含糊或一词多义的项目黑话（比如“材质”到底指母材质、实例还是物理表面类型），用极端生产场景压力测试边界，并把敲定的结论实时写进 `GLOSSARY.md` 与精简的 `docs/adr/`。

它的关键约束是**只存术语定义与高逆转成本决策，不写流水账**：`GLOSSARY.md` 绝不塞实现细节或规格正文，ADR 必须同时满足“难逆转、缺上下文会让人意外、确有真实取舍”三道门槛才会落盘。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/domain-modeling`，也会在讨论术语歧义、创建或更新 `GLOSSARY.md`、或记录高逆转成本的渲染与管线决策（ADR）时自动启用。

| 场景 | 选用技能 |
| --- | --- |
| 想围绕一个新特性系统拷问并同步沉淀术语与 ADR | [grill-with-docs](./grill-with-docs.md)（自动驱动本技能） |
| 只是遇到术语没看懂，想快速听一句大白话 | [wait-what](../productivity/wait-what.md) |
| 需要查验/更新单个术语定义或判断某决策配不配写 ADR | `domain-modeling` |

## Prerequisites

- 写入位置由 `docs/agents/domain.md`（通过 `/setup-ta-skills` 生成）指定；默认是仓库根目录 `GLOSSARY.md` 与 `docs/adr/`，跨子仓边界分明时才启用多上下文 `GLOSSARY-MAP.md`。
- 随技能提供 [GLOSSARY-FORMAT.md](../../skills/engineering/domain-modeling/GLOSSARY-FORMAT.md) 与 [ADR-FORMAT.md](../../skills/engineering/domain-modeling/ADR-FORMAT.md) 格式规范。

## Common questions

**为什么统一用 `GLOSSARY.md` 而不是旧名 `CONTEXT.md`？**

上游在 1.3.0 将 `CONTEXT.md` 更名为 `GLOSSARY.md`，因为对 AI Agent 而言万物皆“上下文”，`GLOSSARY.md` 才能直白表达它是一份领域词汇表。所有技能现在都按 `GLOSSARY.md` 读取，若老仓库仍用旧名可重跑 `/setup-ta-skills` 迁移。

**老仓库完全没有 `GLOSSARY.md`，怎么从零补齐？**

不要等日常顺手慢慢攒。显式跑一次 `/grill-with-docs 帮我为现有仓库梳理并搭建 GLOSSARY.md`，并做好经历多轮深挖提问的心理准备；顺带提及的零星术语在存量老项目里收敛得太慢。

**一个只有一两天的小实验也需要维护术语表和 ADR 吗？**

不需要。术语表收益最大的地方是模块名、资产前缀、通道约定、状态枚举与任务标题等命名边界。一天完事的小原型跳过即可；另外切忌让 Agent 无人审阅地独自生成整本术语表，否则错误断言会被后续会话当成既定事实。

## It's working if

- 当你一句话里混用了两个相近概念时，它会中途停下来追问你到底指哪一个，而不是默默挑一个往下写。
- `GLOSSARY.md` 是在讨论**过程中**逐条就地更新的，而不是拖到最后一口气 dump 出来。
- 对明天就能轻松改回来的普通选择，它会拒绝创建 ADR 并说明未通过三道门槛里的哪一条。
- 每条新增术语都用一两句话定义“是什么”，并用 `_Avoid_` 标明放弃使用的混淆词；术语表变短删冗余的频率和变长一样高。

## Where it fits

**角色**：底层词汇与决策层（Model-invoked Reference）。

**相邻技能**：被 [grill-with-docs](./grill-with-docs.md)、[wayfinder](./wayfinder.md)、[triage](./triage.md) 与 [improve-codebase-architecture](./improve-codebase-architecture.md) 主动加载；与 [codebase-design](./codebase-design.md) 并列构成共享词汇层。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/domain-modeling/SKILL.md)。
