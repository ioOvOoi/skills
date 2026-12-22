## What it does

`wayfinder` 用于规划超出单次会话容量的大型技术美术开荒工程（例如全项目引入 AI 3D 白模 -> Houdini 重拓扑 -> UE5 Nanite/PCG 生态链，或跨端渲染管线大迁移）。它在任务追踪器上维护一张**共享决策地图（`wayfinder:map`）**，通过多轮小步拔掉前沿的“决策单”来逐步驱散迷雾。

它的关键约束是**产出是明确决策，不是直接合并的生产代码**：在路径迷雾散尽、`Not yet specified` 清空并移交给 [to-spec](./to-spec.md) 之前，Agent 不得擅自开始写正式生产模块。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/wayfinder` 触发，平时零上下文占用。

| 规模与状态 | 选用技能 |
| --- | --- |
| 单次会话就能谈透的需求或重构 | [grill-with-docs](./grill-with-docs.md) |
| 跨多天/多周、依赖未知、单窗口装不下的大型开荒工程 | `wayfinder` |
| 迷雾已散、决策地图全部清空，准备落盘规格与切片 | [to-spec](./to-spec.md) -> [to-tickets](./to-tickets.md) |

## Prerequisites

- 必须先运行 `/setup-ta-skills` 配好 `docs/agents/issue-tracker.md`（需要其中的 Wayfinding 操作约定）。
- 若使用 GitHub Issues，请提前手工创建 `wayfinder:map` 及各类型标签（`setup-ta-skills` 不会自动调用 `gh label create`）。

## 地图、迷雾与四类决策单

每张决策单只解决一个具体未知项，按类型分为调研（`research`，会阻塞后续拷问单）、原型（`prototype`）、拷问（`grilling`）与拍板决策。每次只推进处于前沿、无未决阻塞的单子；每拔掉一颗钉子就更新地图并重新评估后续未知项，避免一开始一口气硬排几十张很快过期的死板任务单。

## Common questions

**地图已经清空了，为什么还要再跑 `/to-spec` 和 `/to-tickets`？**

因为 `wayfinder` 的单子回答的是“这条路怎么走”，而不是可施工的垂直实现切片。清空后交给 [to-spec](./to-spec.md) 汇总所有已落定决策、性能预算和验收接缝，再由 [to-tickets](./to-tickets.md) 切出端到端施工单。

**如果某个已经关掉的决策单后来发现选错了，是直接改旧单还是开新单？**

开新单（并在地图里标注旧决策被推翻及原因），保留决策演进轨迹，避免静默篡改历史导致下游引用失去上下文。

**原版里叫 `decision-mapping` 或 `pathfinder` 的技能去哪了？**

都已收敛并更名为 `wayfinder`。

## It's working if

- 在追踪器上存在一张总控地图（`wayfinder:map`），清楚区分了已落定决策、当前可领前沿单与尚待澄清的迷雾区。
- 调研类决策单正确阻塞了依赖它的拷问单，避免在没读一手资料前空谈方案。
- 整个开荒过程中仓库里没有偷跑出未经规格确认的生产代码；如果遇到必须看效果的节点，切出去了 [prototype](./prototype.md) 并留下分支指针。

## Where it fits

**角色**：迷雾开荒流（跨多会话规划入口匝道，接在标准生产流前端）。

**相邻技能**：内部按决策单类型调用 [research](./research.md)、[prototype](./prototype.md)、[grilling](../productivity/grilling.md) 与 [domain-modeling](./domain-modeling.md)；迷雾散尽后移交 [to-spec](./to-spec.md)。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/wayfinder/SKILL.md)。
