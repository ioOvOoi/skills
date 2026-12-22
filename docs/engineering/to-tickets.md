## What it does

`to-tickets` 把一份技术美术规格书、计划或当前已敲定的讨论拆解为一组带**阻塞依赖边（Blocking Edges）**的“曳光弹（Tracer Bullet）”垂直切片任务单，并按依赖顺序发布到配置的任务追踪器。

它的核心约束是**端到端垂直切片 + 规避二进制并发冲突**：每张单子都必须打通一段可演示或可验证的完整链路（例如源数据 -> 管线/Shader -> 引擎 Gym 验收），而非按“先写所有数据层再写所有 Shader”做水平分层；并且会把触碰同一 `.blend` / `.hda` / `.uasset` / 共享 `.tscn` 的任务单标清串行依赖。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/to-tickets` 触发，平时零上下文占用。

- 刚在同一上下文窗口里生成了 [to-spec](./to-spec.md)，准备交给单次/并发会话分头落地时使用。
- 不要拿它去重新拆分本来就已经就绪的外部报障单；外部单走 [triage](./triage.md)。

## Prerequisites

- 必须已完成 `/setup-ta-skills` 并具备有效的 `docs/agents/issue-tracker.md`（决定发布为本地 `.scratch/<feature-slug>/issues/<NN>-<slug>.md` 单文件，还是 GitHub/GitLab 带原生依赖边的子 Issue）。

## 本地与远端发布方式

本地模式严格采用**一单一个文件**（`.scratch/<feature-slug>/issues/<NN>-<slug>.md`），彻底避免多代理并发写入同一个 `tickets.md` 造成竞态覆盖；GitHub/GitLab 模式先发布阻塞前置单，再用原生依赖命令（如 `gh issue create --parent <n> --blocked-by ...`）建边，而非只在正文里写一句纯文本“Blocked by”。

## Common questions

**拆完单以后，Agent 会自动按依赖顺序开始写代码吗？**

不会，`to-tickets` 到发布任务单为止就停下。随后你可以看前沿队列，每单开一个全新会话手动跑 [implement](./implement.md)，或者直接跑 [implement-spec](./implement-spec.md) 由编排器在集成分支上按依赖图推进。

**为什么要求不要在 `/to-spec` 和 `/to-tickets` 之间 `/clear`？**

因为大型规格书存在追踪器上，新窗口重新拉取时容易被输出长度截断、反复浪费工具调用。留在同一窗口紧接着拆单最准最省。

**怎么一眼看出某张任务单其实是假垂直切片？**

问一句：“做完这张单我能演示或验证什么新行为？”答不出来（例如“新建 5 个空接口类”）就是水平切片；另外每条验收标准都必须在基准提交上是**失败状态**，不能还没动手就已经成立。

## It's working if

- 在正式发布前，先给出了一张带编号与阻塞边（`Blocked by`）的完整切片列表供你核对确认。
- 最顶层的起步单没有任何前置阻塞，而且每张单都能独立回答“做完可演示/验证什么”。
- 正文没有易腐烂的文件行号堆砌，涉及同一 Git LFS 二进制资产或共享场景的单子明确标注了串行依赖，前置重构（Prefactoring）排在列表最前面。

## Where it fits

**角色**：标准生产流里的拆单环节（`grill-with-docs -> to-spec -> to-tickets -> implement / implement-spec`）。

**相邻技能**：上游接 [to-spec](./to-spec.md)（建议同窗连续运行）；下游接逐单干净会话的 [implement](./implement.md) 或全图编排的 [implement-spec](./implement-spec.md)。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/to-tickets/SKILL.md)。
