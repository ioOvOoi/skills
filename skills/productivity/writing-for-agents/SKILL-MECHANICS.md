# Skill 机制（SKILL-MECHANICS.md）

本文件是 [`writing-for-agents`](SKILL.md) 面向 skill 的分支：当文档以 skill 形态打包时，多了 frontmatter、调用方式选择与 router skills 三个专属决策。其余所有写作原则均沿用 `SKILL.md` 的通用参考。

## 调用方式（Invocation）

只有两种选择，分别消耗两种负载：

- **Model-invoked（模型自动触发）**：保留 `description`，让 Agent 能自主命中，其他 skill 也能调用它。你依然可以手动输入名字：model-invoked 永远**包含**用户直达，加 `description` 只增加 Agent 发现能力，从不剥夺人类调用。`description` 是该 skill 的顶层上下文指针，必须每轮常驻：以永久上下文负载换取可发现性。内容全是参考的 model-invoked skill，也是存放**共享参考**的场所之一：其他 skill 可以调用它，从而让多个 skill 都要用的参考只住在一处。写法机制：省略 `disable-model-invocation`，编写面向模型的 `description`，带上区分明确的触发分支（`SKILL.md` 里的指针规则全部适用）。
- **User-invoked（仅用户手动触发）**：把 `description` 从 Agent 可达范围里摘除：只有人类手动输入名字才能调用，其他 skill 也无法触发它。上下文负载为 0，但消耗认知负载：人本身就是索引，得记得它存在。写法机制：设置 `disable-model-invocation: true`；`description` 变成面向人类的单行摘要，去掉触发分支清单。

只有当 Agent **必须**自主命中它、或者其他 skill **必须**调用它时，才选 model-invoked。如果它永远只由人工手动触发，就设为 user-invoked，省下常驻上下文负载。

**共享参考外置规则**：如果两个 **user-invoked** skill 都需要同一份共享参考，它**不能**放在其中任何一个里面（两者都没有暴露给模型的 `description`，谁也无法触发对方）。必须把它推到技能体系之外的普通文件里，作为外部参考由两方各自用指针引用。

## 按调用方式拆分（Splitting by invocation）

拆分的调用维度（阶段序列维度见 `SKILL.md`）：当你有一个独特的引导词应当单独触发某份能力，或者别的 skill 必须能够调用它时，才把它拆成一个独立的 model-invoked skill。新增常驻 `description` 会永久花掉上下文负载，因此这份独立可达性必须值回票价。

## Router skills（路由技能）

当 user-invoked skill 多到人记不住时，堆积起来的认知负载可以用 **router skill（路由技能）**来解：只留一个 user-invoked skill（例如 `/ask-ta`），在里面点名其他 skill 及各自何时该用，让人只需要记住这一个入口而不是几十个。注意：它只能**提示（hint）**，永远不能替人自动触发它们，因为 user-invoked skill 没有暴露给模型的 `description`，除人类以外谁也触发不了。
