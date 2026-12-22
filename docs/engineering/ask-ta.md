## What it does

`ask-ta` 是整套游戏技术美术技能的总路由器。你用自然语言描述手头处境（比如改一个 40 行着色器、排查画面闪烁、开荒一套新管线，或在长会话交界处拿不准怎么处理上下文），它会先读取对应技能的 `SKILL.md` 真值，再给出最匹配的路由档位、推荐调用顺序以及关键人工拍板点。

它只做推荐并在此停下：不会替你开跑拷问、不会生成规格书、不会打开生产文件修改代码，也不会直接触发它点名的其他技能。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/ask-ta` 触发，Agent 不会主动调用，平时零上下文占用。

| 当前处境 | 推荐去向 |
| --- | --- |
| 15 至 30 分钟的单点微调（溶解 `.gdshader`、小批处理脚本） | 快车道：1 轮确认后直接叠加 [shader-lookdev](./shader-lookdev.md) 或 [dcc-comfy-pipeline](./dcc-comfy-pipeline.md) 并自检交付 |
| 正式母材质架构、跨软件插件或编辑器工具 | 标准生产流：[grill-with-docs](./grill-with-docs.md) ->（可选 [prototype](./prototype.md)）-> [to-spec](./to-spec.md) -> [to-tickets](./to-tickets.md) -> [implement](./implement.md) / [implement-spec](./implement-spec.md) -> [code-review](./code-review.md) -> [retro](./retro.md) |
| 跨周大型重构或新渲染体系开荒 | 迷雾开荒流：[wayfinder](./wayfinder.md) 建决策地图，拔完迷雾后转 [to-spec](./to-spec.md) |
| 画面伪影、掉帧、导出破面或 Cook 崩溃 | 专项匝道：[diagnosing-bugs](./diagnosing-bugs.md) |
| 美术报障、渲染需求与外部 PR 堆积 | 专项匝道：[triage](./triage.md) |
| 母材质开关臃肿或工具库耦合严重 | 专项匝道：[improve-codebase-architecture](./improve-codebase-architecture.md) |
| 已经确定要用某个技能 | 直接调用目标技能，不需要绕经 `ask-ta` |

## 三档变速与阶段边界

`ask-ta` 把任务按体量分成三档（快车道、标准生产流、迷雾开荒流），避免拿重型文档流程去改一个描边参数。同时它在阶段交界处提供上下文决策树（详见 [PHASE-BOUNDARIES.md](../../skills/engineering/ask-ta/PHASE-BOUNDARIES.md)），按 `Continue -> /clear -> /handoff -> Subagent -> /compact` 的优先级决定保留还是清空窗口。

## Common questions

**为什么它有时候说某几个技能“没安装”？**

因为所有 User-invoked 技能都设置了 `disable-model-invocation: true`，宿主不会把它们注入给模型的可见技能清单里，模型常误以为清单就是全部。确认技能是否存在的唯一权威是 [.claude-plugin/plugin.json](../../.claude-plugin/plugin.json) 或你的本地技能链接目录，直接输入 `/技能名` 仍可触发。

**它能帮我扫描本机其他仓库或我自己写的私有技能吗？**

不能。`ask-ta` 是一张手工维护的路由表，只认识本仓库主推分桶（`engineering/` 与 `productivity/`）里的技能，不会扫描本地已安装的其他插件。

**路由给的流程说明和我记忆里的技能行为不一致怎么办？**

以对应技能的 `SKILL.md` 为准。`ask-ta` 是次级索引；如果它没读取目标 `SKILL.md` 就凭简介建议跳过 `/to-spec` 或某个检查步骤，请明确要求它先打开源 `SKILL.md` 核对。

## It's working if

- 回复结尾停在“下一步该输入什么命令”，没有越界直接开始写代码或创建任务单。
- 它按任务体量选对了快车道、标准生产流或迷雾开荒流，而不是无论大小都套同一条长链路。
- 在推荐跨阶段流程时，明确标出了哪里需要人工审查，以及哪两个步骤之间该保留上下文、哪之间可以 `/clear`。
- 当它解释某个具体技能的行为时，执行轨迹里确实读取了对应的 `SKILL.md`。

## Where it fits

**角色**：全局独立路由器（Standalone Router），位于所有工作流之上，本身不是链路步骤。

**核心下游**：日常新需求最常转入 [grill-with-docs](./grill-with-docs.md)，三大入口匝道分别指向 [diagnosing-bugs](./diagnosing-bugs.md)、[triage](./triage.md) 与 [improve-codebase-architecture](./improve-codebase-architecture.md)。新仓库首次接入先由你手动运行 [setup-ta-skills](./setup-ta-skills.md)。源定义见 [SKILL.md](../../skills/engineering/ask-ta/SKILL.md)。
