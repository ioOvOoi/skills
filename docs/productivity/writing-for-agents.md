## What it does

`writing-for-agents` 是编写高质量 **Agent 消费文档**（`SKILL.md`、`AGENTS.md` / `CLAUDE.md`、上下文指针、规格与任务单模板）的设计方法论：涵盖指针写法、渐进式披露层级、完成标准约束、主导词（Leading Words）与去冗余裁剪测试。

它的关键约束是**读者是已经读遍互联网的 Agent，而不是需要入门科普的人类**：每一句解释性废话和重复规则都在浪费注意力预算，唯一该留下的是会真实改变 Agent 行为的精准指令与指针。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/writing-for-agents`，也会在新建或编辑 Skill、精简或修改 `AGENTS.md` / `CLAUDE.md` 时自动启用。

| 你的目标 | 选用技能 |
| --- | --- |
| 编写或审查给 Agent 读的 Skill、`AGENTS.md` / `CLAUDE.md` 与指针 | `writing-for-agents` |
| 给人类看懂 Shader / VEX / 管线代码拓扑加流程图注释 | [visual-code-comments](../engineering/visual-code-comments.md) |
| 从刚结束的踩坑会话里提炼环境与规范改进 | [retro](../engineering/retro.md)（内部会自动加载本技能） |

## Prerequisites

- 技能内嵌的细则与结构机制详见 [SKILL-MECHANICS.md](../../skills/productivity/writing-for-agents/SKILL-MECHANICS.md)。

## 裁剪核心：No-Op 测试

删掉文档里的某一行，问自己一句：**Agent 的实际行为会改变吗？** 如果答案是“不会”，它就是一句空话（no-op），应当整句删掉而不是修辞润色。同时遵循“渐进式披露”：只在特定分支才用得上的细则拆到独立引用文件、留在指针背后，别无条件塞进常驻 `AGENTS.md` / `CLAUDE.md` 让每一次无关会话都跟着买单。

## Common questions

**能直接让 Agent 自己按本技能把新 Skill 写完就收工吗？**

可以起初稿，但不能直接照单全收。放手让模型自己写往往会堆砌大量“它本来就懂”的科普解释，也不会主动执行 no-op 删减或提炼主导词。本技能更大的价值在于拿它**复核和裁剪初稿**。

**某条经验刚踩过坑，应该写进常驻 `AGENTS.md` 还是放在 Skill 指针后面？**

看它触发频率：如果只有 1/10 的会话才用得上，塞进常驻文件就会白白稀释另外 9/10 会话的注意力。高频必读或目录路由放 `AGENTS.md`，分支细则沉入子文档并配一条清晰说明“何时去读”的上下文指针。

**原版 `/writing-great-skills` 去哪了？**

上游在 v1.1 将其更名为 `writing-for-agents`，没有保留别名，因为这套指针、渐进披露与裁剪法则同样适用于 `AGENTS.md`、规格书与任务单，不止局限于技能文件。

## It's working if

- 文档越改越短，但每次实跑后的行为准度不降反升，常驻文件只留真正高频的约束与指针。
- 你能指出文档里的关键主导词（如“窄接缝”“红绿”“曳光弹”），并观察到它在多处引导了 Agent 的取舍。
- 同一条规则没有在两处重复抄写；分支专用的参考内容已拆到独立文件并放在清晰触发指针之后。

## Where it fits

**角色**：通用元规范参考（Model-invoked Reference）。

**相邻技能**：是 [retro](../engineering/retro.md) 的直接上游依赖（每次提议改规则或新建指引前都会加载它），也约束着本仓库所有 `SKILL.md` 与文档的写作原则。总路由见 [ask-ta](../engineering/ask-ta.md)，源定义见 [SKILL.md](../../skills/productivity/writing-for-agents/SKILL.md)。
