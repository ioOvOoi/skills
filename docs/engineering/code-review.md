## What it does

`code-review` 对自指定基准点（Commit、分支、Tag 或 merge-base）以来的代码、Shader 与管线脚本改动执行**双轴并行审查**：**Standards 轴**核查是否符合仓库规范与 TA 坏味道基线，**Spec 轴**核查是否完整且不多不少地实现原始规格书与性能预算。两条轴分别在独立的新上下文子智能体里运行，互不偷看对方推理。

它的关键约束是**拒绝把双轴混为一个总分**：报告分别列出每一轴最严重的问题，不允许用“规范很漂亮”掩盖“需求做漏了”，也不允许用“功能能跑”掩盖“变体爆炸或 UI 耦合”。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/code-review` 并指定基准点（例如 `dev`、`HEAD~3`），也会在你要求审查分支、PR 或未提交改动时自动启用。

| 当前情况 | 选用技能 |
| --- | --- |
| 已有 diff，想同时核查实现质量与规格完整度 | `code-review` |
| 还没写代码，想先围绕接口接缝做红绿验证 | [tdd](./tdd.md) |
| 要推进整张任务单并自动衔接审查 | [implement](./implement.md) |
| 整个模块或母材质库长期腐化，不是单次 diff 问题 | [improve-codebase-architecture](./improve-codebase-architecture.md) |

## Prerequisites

- 必须提供可解析的基准点（未指定时会先问你，引用无效或 diff 为空会直接报错退出，不浪费子智能体）。
- **Standards 轴**零前置，会自动读取仓库内 `CODING_STANDARDS.md`、`CONTRIBUTING.md`、`docs/agents/ta-stack.md`、`GLOSSARY.md` 与 `docs/adr/`，仓库显式规范永远优先于内置坏味道基线。
- **Spec 轴**依赖可找到的规格书/任务单（提交信息单号 -> 传入路径 -> `.scratch/` / `docs/` / `specs/` -> 询问用户）。若无规格书则跳过 Spec 子智能体并明确注明 “no spec available”，绝不凭空臆造需求。

## 五类坏味道基线（A 至 E）

除通用 Fowler _Refactoring_ 12 条结构坏味道（E）外，TA 版内置四类专项启发式提示：Shader 与材质架构（A：变体爆炸、逐像素冗余、数值脆弱点、底层管线外露）、引擎运行时与工具（B：每帧轮询滥用、UI 绑死批处理、硬编码路径与 UID 风险、无界资源增长）、DCC/ComfyUI/LFS（C：`bpy.ops` 上下文脆弱调用、Houdini 逐点 Python 循环、ComfyUI UI/API JSON 混用与脏 Albedo、LFS 漏配与大模型权重泄漏），以及可读性流图注释（D：天书式无图长代码、过期流图撒谎、复读机注释）。静态检查已拦截的项直接跳过。

## Common questions

**如果某个宿主的内置 `/code-review` 命令和这个技能重名怎么办？**

同名冲突由宿主解析机制决定。若希望明确指向本技能，可以使用插件命名空间 `/ioovooi-ta-skills:code-review`，或在宿主配置里关闭内置技能；详见 [.out-of-scope/harness-name-collisions.md](../../.out-of-scope/harness-name-collisions.md)。

**内置坏味道基线和我们项目自己的规范冲突怎么办？**

以仓库显式规范为准。本技能的两条铁律明确规定：仓库文档拥有最高优先级，坏味道基线永远只是供人裁量的启发式风险提示（例如“疑似 Feature Envy”），不是死板硬报错。

**Standards 轴查出问题但 Spec 轴全绿，算通过审查吗？**

不算“整体通过”，报告会如实并列呈现两轴结果与各自最严重条目，由你根据合并风险决定先修还是放行。

## It's working if

- 启动子智能体前先验证了基准点存在且 diff/未跟踪文件非空，并检查是否误混入临时缓存或大二进制文件。
- 报告中 Standards 与 Spec 两轴严格分栏、各列最严重问题，没有合并成一个含糊的“总体良好”。
- 每条 Spec 问题都引用了规格书原文行，每条 Standards 问题都引用了仓库规则文件或具体坏味道名称及代码 hunk。
- 在没有规格书时明确写明跳过 Spec 轴，没有自己编造验收标准。

## Where it fits

**角色**：标准生产流的验收关口（`implement` 之后、`pr` 与 `retro` 之前），也可随时对任意分支/diff 独立运行。

**相邻技能**：由 [implement](./implement.md) 与 [implement-spec](./implement-spec.md) 收尾调用；审查发现需沉淀为长期规范时交给 [retro](./retro.md)；发 PR 时再接 [pr](./pr.md)。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/code-review/SKILL.md)。
