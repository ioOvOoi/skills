## What it does

`implement-spec` 在一条集成分支上按阻塞依赖图推进整份规格书下的全部任务单。主会话只充当轻量编排器，把每张无阻塞的前沿任务单委派给独立 Git Worktree 中的全新上下文 Implementer 子智能体执行，合入后再解锁下一批前沿，收尾统一跑双轴 [code-review](./code-review.md) 并修复。

它的核心约束是**游戏工程二进制并发红线**：纯文本且职责隔离的模块（独立 `.ush`/`.gdshaderinc`/Python/C++/GDScript）可并行多 Worktree 推进；任何触碰同一 Git LFS 二进制资产（`.uasset`、`.umap`、`.blend`、`.hip*`、`.hda*`、`.fbx`、`.glb`）或共享场景（`.tscn`/顶层母材质）的任务单**严禁并发**，即使追踪器上没标阻塞边也必须排队串行合入。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/implement-spec` 触发，Agent 不会自行调用。

| 场景 | 选用技能 |
| --- | --- |
| 整份规格书已拆成多张有依赖边的任务单，想自动化并发跑完 | `implement-spec` |
| 只做一张独立任务单，或希望全程亲自盯着每一步 | [implement](./implement.md) |
| 规格书还没拆成独立任务单 | 先跑 [to-tickets](./to-tickets.md) |

## Prerequisites

- 必须已完成 `/setup-ta-skills`（需要 `docs/agents/issue-tracker.md` 与 `docs/agents/ta-stack.md`），并拥有 [to-spec](./to-spec.md) 与 [to-tickets](./to-tickets.md) 产出的规格书和带阻塞边的任务单。
- 必须在干净的 Git 仓库中运行，确保 Worktree 创建与清理不会破坏未提交工作。

## 集成分支与 Worktree 生命周期

每张前沿任务单都会在基于集成分支最新头部的独立 Worktree 上开工，由单独的 Merger 子智能体合回集成分支，完成后更新前沿队列。全图合完后统一触发一次针对整份规格书的双轴 [code-review](./code-review.md)，由一个全新 Implementer 统一修复问题；若追踪器通过 PR/MR 关单，则在首个单子合入后开启 Draft PR/MR，并在收尾时用 [pr](./pr.md) 模板更新正文（保留 `Closes #...` 关单引用）后清理全部临时 Worktree。

## Common questions

**两个并行 Implementer 在 Worktree 里各自跑测试都报绿，为什么合入主线后却挂了？**

常见原因有两个：一是某项关键测试因 Worktree 缺少本地依赖/引擎路径而被静默 skip 却报成绿色；二是两个纯文本模块对同一字段各自起了不同名字。因此合并前要确认 Worktree 真实跑了关键验证（不可接受不明原因的 skip），收尾的全图 `code-review` 会重点揪出命名分裂和漏项。

**一定要用 GitHub 吗？我用本地 `.scratch/` 能不能跑？**

能。只要 `docs/agents/issue-tracker.md` 配置了本地 Markdown 模式，它就不会硬要求开 GitHub Draft PR，而是按本地规范在集成分支上推进并将各任务单状态更新为已完成。

**碰到阻塞边已经合入、但下游单子还是没启动怎么办？**

检查前沿调度记录以及是否存在隐式的二进制资产互斥排队（比如上游单虽然结束但还没完成合入集成分支，或与当前正在跑的另一个单碰到了同一个 `.blend`/`.tscn`）。

## It's working if

- 开工前先绘出了任务依赖图并明确标出了哪些任务单因触碰同一 LFS 二进制或共享场景而强制串行。
- 主会话只传递规格路径、任务单号与前置 SHA 等轻量指针，没有亲自下场把所有实现代码塞进主窗口。
- 最终在集成分支上执行了一次对照整份规格书的 [code-review](./code-review.md)，且临时 Git Worktree 在收尾时被全部清理干净。
- 若开了 PR/MR，更新正文后依然保留了原有的 closing references（如 `Closes #12`）。

## Where it fits

**角色**：标准生产流里的并行执行分支（替代逐张手动执行 [implement](./implement.md)）。

**相邻技能**：上游吃进 [to-spec](./to-spec.md) 与 [to-tickets](./to-tickets.md) 的任务图；每个 Worktree 内部调用 [tdd](./tdd.md)、[shader-lookdev](./shader-lookdev.md)、[dcc-comfy-pipeline](./dcc-comfy-pipeline.md) 与 [asset-validation](./asset-validation.md)；收尾调用 [code-review](./code-review.md) 与 [pr](./pr.md)。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/implement-spec/SKILL.md)。
