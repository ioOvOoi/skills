## What it does

`grill-with-docs` 面向工程仓库开展深度设计树拷问，按前沿分轮问透渲染路径、帧预算、美术师暴露参数手感与极端边界，并在对话进行的同时把敲定的术语与高逆转成本决策实时写入 `GLOSSARY.md` 与 `docs/adr/`。

它与其他拷问技能的核心区别是**有状态（Stateful）**：`grill-me` 只把清晰想法留在你脑子里，而 `grill-with-docs` 会直接读取代码/配置并把术语和 ADR 落盘到仓库里。

## When to reach for it

**调用模式**：User-invoked。只能由你手动输入 `/grill-with-docs` 触发，Agent 不会自行调用。

| 当前情况 | 选用技能 |
| --- | --- |
| 不在任何工程目录，或纯构思无须读/写仓库文件 | [grill-me](../productivity/grill-me.md) |
| 在工程仓库内，且是单次会话能谈清的需求或重构 | `grill-with-docs` |
| 跨多会话的大型开荒工程（如全项目新渲染管线） | [wayfinder](./wayfinder.md) |
| 决策卡在主美、渲染主程或策划脑子里 | [to-questionnaire](../productivity/to-questionnaire.md) |

## Prerequisites

- 必须在可写的工程仓库目录内运行（按需创建/更新 `GLOSSARY.md` 与 `docs/adr/`，不需预先手工建空文件）。
- 自身委托 [grilling](../productivity/grilling.md) 与 [domain-modeling](./domain-modeling.md) 工作，这两个依赖技能必须同时已安装。

## 留痕边界（Paper Trail）

一场会话产生的三类共识落点并不相同：敲定的**领域术语**即时写入 `GLOSSARY.md`；通过三道门槛的**难逆转取舍**写入 `docs/adr/`；而**其余具体实现约定**只留在当前对话窗口里。因此拷问结束后不要立刻 `/clear`，建议留在同一个上下文窗口直接接 [to-spec](./to-spec.md) 或 [implement](./implement.md)。

## Common questions

**什么时候选 `grill-with-docs`，什么时候选 `/wayfinder`？**

判断标尺很简单，就是**会话数量**：一次会话能钉死的需求用 `grill-with-docs`；跨多天、迷雾重到单窗口装不下的大型管线工程用 [wayfinder](./wayfinder.md) 建决策地图。

**为什么拷问完一轮，`docs/adr/` 里还是空的？**

这是正常现象。ADR 需要同时满足“难逆转、缺乏上下文令人意外、存在真实取舍”三个条件，大多数日常需求压根没有 ADR 级别的决定。只要术语表变准确且边界聊透了，零份 ADR 反而是干净健康的信号。

**聊到“水面高光到底该偏油还是偏清”这种嘴上答不出来的题怎么办？**

立刻暂停拷问，切出去跑 [prototype](./prototype.md)（Lookdev 分支）进引擎同屏看效果，拿到答案后回来一句话拍板。在不可拷问的问题上硬聊是会话拖长爆窗的头号元凶。

## It's working if

- Agent 先读了工程里相关的代码、配置或 `docs/agents/ta-stack.md`，没有问出能从仓库直接查到的事实。
- 提问按前沿分轮推进，后一轮明显建立在你上一轮回答的基础上，遇到歧义术语会当场就地更新 `GLOSSARY.md`。
- 结束时你清楚哪些决定进了文件、哪些决定还只在当前窗口里，准备就绪后可直接无缝转入 `/to-spec` 或 `/implement`。

## Where it fits

**角色**：标准生产流的起点（`grill-with-docs -> (prototype) -> to-spec -> to-tickets -> implement -> code-review -> retro`）。

**相邻技能**：底层依赖 [grilling](../productivity/grilling.md) 与 [domain-modeling](./domain-modeling.md)；无仓库对偶是 [grill-me](../productivity/grill-me.md)；跨多会话升级版是 [wayfinder](./wayfinder.md)；下游直连 [to-spec](./to-spec.md) 或单会话 [implement](./implement.md)。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/grill-with-docs/SKILL.md)。
