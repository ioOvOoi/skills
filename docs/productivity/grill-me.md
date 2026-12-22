## What it does

`grill-me` 面向一个还很模糊的想法（美术风格方案、新管线蓝图、技术分享提纲）按设计树前沿分轮拷问，直到每个隐含假设都被摆上台面并拍板。

它的关键约束是**完全无状态（Stateless）**：不需要身处工程仓库，也不往磁盘写任何 `GLOSSARY.md` 或 ADR 文件，唯一的产物是你脑子里更清晰的方案。

## When to reach for it

**调用模式**：User-invoked。只能由你手动输入 `/grill-me` 触发，建议在全新的空白对话中开启，并且关闭宿主自带的 plan mode（plan mode 会催促模型赶快给方案，而不是持续追问）。

| 当前处境 | 选用技能 |
| --- | --- |
| 不在代码仓库里，纯构思或跨领域选题 | `grill-me` |
| 在游戏/工具仓库内，想对齐代码并沉淀术语与 ADR | [grill-with-docs](../engineering/grill-with-docs.md) |
| 规模太大、一次会话谈不完的开荒工程 | [wayfinder](../engineering/wayfinder.md) |

## Prerequisites

- 必须同时安装底层原语 [grilling](./grilling.md)（`grill-me` 的主体就是委托它分轮拷问）。

## 不可拷问的问题立刻停下来

有些题（比如“交互手感该偏硬还是偏软”“三张 UI 页还是一张长表单”）嘴上聊十轮也答不出来。遇到这类问题应立刻暂停拷问，切出去跑 [prototype](../engineering/prototype.md) 做出可看可摸的抛弃式原型，看一眼后再回来一句话定案。同时记住主动掌控范围，切忌一路回答“同意、同意、同意”导致最终方案其实全是模型自己拍的板。

## Common questions

**一场拷问通常有多少轮、什么时候结束？**

按**轮数**算而不是题数。通常 3 至 5 轮就能覆盖一棵中等设计树，当“前沿”（所有前置已敲定但尚未回答的分支）为空时结束。如果冒出上百个问题，通常是初始范围过大，先拆小再逐块拷问。

**能改回一次只问一个问题吗？**

可以。在你的 `AGENTS.md` / `CLAUDE.md` 中加一句：`When grilling, ask one question at a time.` 即可覆盖默认的分轮方式。

**聊完觉得想法很清楚了，下一步接什么？**

如果已经决定进仓库落地，就把结论带入 [grill-with-docs](../engineering/grill-with-docs.md) 对齐现有代码并建术语表；如果需跨目录迁移，先用 [handoff](./handoff.md) 写交接单。

## It's working if

- 你在对话中至少反驳或纠正了 Agent 的某个默认假设，而不是一路点头通过。
- 问题按前沿分批到达，每一轮明显基于你上一轮的回答展开，没有提前问依赖未定前提的废话。
- 结束时你能够脱稿向没参会的同事解释清楚每一个关键取舍。

## Where it fits

**角色**：无状态独立构思工具（Standalone）。

**相邻技能**：底层依赖 [grilling](./grilling.md)；有仓库且需落盘文档时改用 [grill-with-docs](../engineering/grill-with-docs.md)；遇到不可靠嘴拍板的视觉/交互问题切去 [prototype](../engineering/prototype.md)。总路由见 [ask-ta](../engineering/ask-ta.md)，源定义见 [SKILL.md](../../skills/productivity/grill-me/SKILL.md)。
