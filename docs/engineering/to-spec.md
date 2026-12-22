## What it does

`to-spec` 把当前会话里已经拷问清楚的技术美术方案直接合成为结构化规格书（涵盖渲染路径约束、帧耗时与变体预算、美术师暴露参数、二进制资产边界以及验证接缝），并发布到项目任务追踪器。

它的关键约束是**只合成、不重问**：它不再重新采访你一遍，而是从现有对话、`GLOSSARY.md`、`docs/adr/` 与已有的原型分支里提炼已敲定的决定。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/to-spec` 触发，平时零上下文占用。

- 刚在同一个窗口里聊完 [grill-with-docs](./grill-with-docs.md)（不要先 `/clear`），或者刚清完一张 [wayfinder](./wayfinder.md) 决策地图，而且这项工作跨多会话、值得正式落盘时使用。
- 如果单次会话就能写完，可以直接跳过 `to-spec` 走 [implement](./implement.md)，省去文档开销。
- 如果已经有了规格书，需要拆成可独立认领的任务单，转去 [to-tickets](./to-tickets.md)。

## Prerequisites

- 必须已由 `/setup-ta-skills` 配置好 `docs/agents/issue-tracker.md`（知道规格书发到 `.scratch/<feature>/` 还是 GitHub/GitLab Issues）以及 `docs/agents/ta-stack.md`。

## 接缝写在散文之前

规格书不是长篇需求小作文，而是供下游拆分、实现和双轴审查共同核对的**决策记录（Decision Record）**。其中最承重的一块是预先敲定的**验证与测试接缝（Seams）**：确定性模块在哪些无头接口做红绿验证，视觉模块在哪个 Lookdev Gym 以什么光照和性能预算验收。后续 [tdd](./tdd.md) 只允许在这些接缝写测试，[code-review](./code-review.md) 的 Spec 轴也按它逐条核对。

## Common questions

**为什么不跳过 `to-spec`，直接从拷问跳到 `/to-tickets`？**

单次会话的小任务可以跳过；但跨多会话的正式工程如果跳过规格书，往往会丢失全局的接缝约束、帧预算与不做什么的边界，拆出来的任务单极易漏项或各自为战。

**为什么刚跑完 `/grill-with-docs` 要立刻跑 `/to-spec`，中间不能 `/clear`？**

因为拷问时达成的大部分具体实现共识只留在当前上下文窗口里，并没有全写进 `GLOSSARY.md`。一旦先清空，`/to-spec` 就只能凭空重猜或逼你重说一遍。

**旧版 `/to-prd` 去哪了？如果是纯架构重构也能用这个模板吗？**

上游已将 `/to-prd` 更名为 `to-spec`。纯重构或模块边界调整完全适用，重点把目标接缝、不变约束、性能红线与回滚风险写清楚即可。

## It's working if

- 生成过程中没有再次把你拷问一遍，而是直接把当前会话的结论、术语和相关 ADR 浓缩成文。
- 规格书明确列出了目标引擎约束、性能/变体预算、不做范围（Non-goals）以及可验证的接缝清单，没有塞满具体代码行号或易过期实现细节。
- 它准确发布到了 `docs/agents/issue-tracker.md` 指定的追踪器位置。

## Where it fits

**角色**：标准生产流里的收敛枢纽（`grill-with-docs -> to-spec -> to-tickets -> implement -> code-review -> retro`）。

**相邻技能**：上游承接 [grill-with-docs](./grill-with-docs.md) 或已清零的 [wayfinder](./wayfinder.md) 地图；下游建议在**同一上下文窗口**紧接 [to-tickets](./to-tickets.md) 防止重复拉取大规格被截断。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/to-spec/SKILL.md)。
