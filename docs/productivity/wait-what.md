## What it does

当你没看懂 Agent 刚刚那条回复时，输入 `/wait-what` 喊停，它会结合当前工程的 `GLOSSARY.md` 与上下文，把刚才绕口、跳步或塞满生造黑话的那段解释**用直白清晰的大白话重新讲一遍**。

它的关键约束是**补齐缺失前提，而不是把句子暴力删短**：很多时候人没看懂不是因为字多，而是模型跳过了关键前提或擅自换了一套术语。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/wait-what` 触发，平时零上下文占用，可以在任何技能执行中途随时插一句。

## Common questions

**它和让模型“总结成三句话”有什么区别？**

“总结成三句话”只会砍掉字数，常常连唯一能帮你理解的前提也一并砍没了。`wait-what` 会主动检查刚才跳过了哪层前提、替换回了哪个 `GLOSSARY.md` 里的项目真词，目标是让你真的听懂而不是字更少。

**我连续用两次 `/wait-what` 会不会越说越冷硬敷衍？**

不会是好的表现。如果第一遍换种说法仍不清楚，可以补充一句“具体卡在哪个词或哪一步”，它会继续拆解前提并给出贴近当前引擎/管线的直白类比，而非变得更短更凶。

**老是在同一个项目里反复触发 `/wait-what` 说明什么？**

通常说明你们之间还没对齐项目黑话。此时与其事后次次重讲，不如跑一次 [grill-with-docs](../engineering/grill-with-docs.md)（驱动 [domain-modeling](../engineering/domain-modeling.md)）把统一术语钉进 `GLOSSARY.md`。

## It's working if

- 重讲后的版本既更短又更清楚，补上了上一条回复里被跳过的关键前提。
- 把模型刚才临时发明的别扭名词替换回了你项目 `GLOSSARY.md` 里既有的标准术语。
- 没有顺手启动新任务或改写文件，只是把刚才那一段话讲明白了。

## Where it fits

**角色**：随时可插话的对话纠偏工具（Standalone），可叠加在任何会话或技能执行过程中使用。

**相邻技能**：治标是 `wait-what`，治本是 [grill-with-docs](../engineering/grill-with-docs.md) 与 [domain-modeling](../engineering/domain-modeling.md)（事前统一术语）。总路由见 [ask-ta](../engineering/ask-ta.md)，源定义见 [SKILL.md](../../skills/productivity/wait-what/SKILL.md)。
