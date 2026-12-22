## What it does

`implement` 按一份规格书或单张任务单执行端到端实现，严格遵守二进制资产保护红线，按任务类型在约定接缝处驱动 [tdd](./tdd.md)、[shader-lookdev](./shader-lookdev.md)、[dcc-comfy-pipeline](./dcc-comfy-pipeline.md)、[asset-validation](./asset-validation.md) 与 [visual-feedback](./visual-feedback.md)，完成提交后自动调用 [code-review](./code-review.md) 做双轴审查。

它的核心约束是**单张任务单、单次干净执行、只动约定接缝**：它不替你调度多分支并发队列，也绝不顺手重构无关文件或擅自放宽验收标准。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/implement`（可附任务单号或规格路径）触发，Agent 不会自行调用。

| 当前情况 | 选用技能 |
| --- | --- |
| 手里有一张独立任务单，或单次会话装得下的小规格 | `implement` |
| 有一张带阻塞依赖边的多单任务图，想并发集成到集成分支 | [implement-spec](./implement-spec.md) |
| 还没有明确规格或任务单，需求仍模糊 | 先跑 [grill-with-docs](./grill-with-docs.md) -> [to-spec](./to-spec.md) |
| 只是排查一个报错或画面闪烁，不是按单开发 | [diagnosing-bugs](./diagnosing-bugs.md) |

## Prerequisites

- 涉及追踪器取单时，依赖 `/setup-ta-skills` 写好的 `docs/agents/issue-tracker.md` 与 `docs/agents/ta-stack.md`。
- 若从 `/to-tickets` 切过来，建议每做一张新任务单前先 `/clear`，从干净上下文开始读单，避免前面会话的废话污染判断。

## Common questions

**它跑完并提交了代码，为什么我的任务单还是 Open、验收勾选框也没打勾？**

因为 `implement` 不会稳定自动替你关单或勾选追踪器清单。收尾后请自行核对验收证据并在 GitHub/GitLab 或本地 `.scratch/` 文档里更新状态（如果走 [implement-spec](./implement-spec.md)，合入和关单由编排层按追踪器契约统一推进）。

**我可以在同一个会话里一口气运行 `/implement #1 #2 #3` 吗？**

不建议。连续塞进多张单容易迅速撑爆智能窗口并导致范围串味。想并发推进多张单请用 [implement-spec](./implement-spec.md)，想手动稳扎稳打则一单一开新会话。

**在全新会话里跑 `/implement #2`，它怎么保证找对文件而不是瞎猜？**

务必确保 `docs/agents/issue-tracker.md` 配置正确，并且直接传准确的本地路径或完整单号。如果追踪器是本地 `.scratch/` 目录，直接传任务单相对路径比裸编号更稳妥。

## It's working if

- 实现过程只触碰任务单要求的模块与资产，遇到需要改写二进制 `.uasset` / `.blend` 等高风险动作时遵守安全红线。
- 确定性管线与校验逻辑在约定接缝处走完了红绿验证，Shader/材质/贴图改动附带了编译校验与多模态抓图或 30 秒人工验视清单。
- 完成提交后自动触发了 [code-review](./code-review.md)，并原样呈现了 Standards 与 Spec 两轴结论，没有自己悄悄吞掉审查问题。

## Where it fits

**角色**：标准生产流的执行核心（`grill-with-docs -> to-spec -> to-tickets -> implement -> code-review -> retro`）。

**相邻技能**：上游接 [to-tickets](./to-tickets.md)（或单会话直连 [grill-with-docs](./grill-with-docs.md)）；执行期驱动 [tdd](./tdd.md)、[shader-lookdev](./shader-lookdev.md)、[dcc-comfy-pipeline](./dcc-comfy-pipeline.md)、[asset-validation](./asset-validation.md) 与 [visual-feedback](./visual-feedback.md)；收尾衔接 [code-review](./code-review.md) 与 [retro](./retro.md)。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/implement/SKILL.md)。
