## What it does

`diagnosing-bugs` 是针对渲染伪影（闪烁、黑块、精度抖动）、GPU/CPU 掉帧、导入/Cook 崩溃与工具报错的**六阶段诊断闭环**：先建紧反馈环 -> 最小化复现 -> 多元可证伪假设 -> 单变量插桩测量 -> 修复并加防回归 -> 清理调试痕迹。

它的关键约束是**没有亲眼跑红的反馈闭环，严禁进入猜测和改代码阶段**：在证明自己能稳定复现问题之前，任何代码修改都只是瞎猜。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/diagnosing-bugs`，也会在你说“排查/调试一下”、报告画面异常、掉帧卡顿、打包报错或管线崩溃时自动启用。

| 现象 | 选用技能 |
| --- | --- |
| 已知报错/闪烁/掉帧，要查清根因并彻底修复 | `diagnosing-bugs` |
| 外部报来一堆未核实的 Bug 单，先分类查重与分诊 | [triage](./triage.md) |
| 还没修完的功能实现，想围绕正常行为写红绿测试 | [tdd](./tdd.md) |
| 刚合并代码结果还没出现故障，只是想审 diff | [code-review](./code-review.md) |

## Prerequisites

- 建议先有 `docs/agents/ta-stack.md`（确认无头 CLI 路径与二进制资产保护红线），但无配置也能工作。
- 展示命令与日志前必须先脱敏一切 Perforce 密码、Token 等敏感凭据（替换为 `<REDACTED>`）。

## TA 反馈闭环优先级

从快到慢依次优先：1. 无头命令行单点复现（Godot `--headless`、UE5 `-run=pythonscript` / `-CookSinglePackage`、`hython` / `blender -b`、ComfyUI 固定 `seed` `.api.json`、`git lfs pointer --check`）；2. 固定机位与种子的最小复现关直启（`L_Repro` / `repro.tscn`）；3. 假彩色探针 Shader（`NaN`/`Inf` 输出纯品红）；4. RenderDoc / `stat gpu` / Unreal Insights / Godot Visual Profiler 耗时基线；5. 渲染特性或 `git bisect` 二分；6. 人机协同脚本（HITL 最后手段）。

## Common questions

**性能掉帧时能靠多打几行日志排查吗？**

不行。本技能强制走性能分支（Perf Branch）：先分清瓶颈在 CPU Game Thread、Render Thread、GPU Vertex、Pixel 带宽还是 PSO 编译，记录优化前的毫秒基线，再做单变量对照实验。先测量，后动手。

**之前已经跑过 `/triage` 核实过这个 Bug，还需要再跑第一阶段吗？**

通常快得多，因为分诊笔记已经给了你初步复现线索，但本技能依然要求你亲手跑红一次并把场景裁剪到最小承重集合，确保当前修复对准的是同一个问题且拥有现成的回归校验。

**原版 `/diagnose` 去哪了？为什么调试日志要带 `[DEBUG-xxxx]` 前缀？**

上游已将 `/diagnose` 重命名为 `diagnosing-bugs`。强制加唯一前缀标签（如 `[DEBUG-7c3a]`）是为了收尾阶段能用一条检索命令把所有临时探针、CVar 覆盖与调试着色器输出连根删干净，避免污染生产材质。

## It's working if

- Agent 在动第一行生产代码前，展示了已经脱敏且亲手跑红至少一次的复现命令、日志或假彩色探针结果。
- 最小化裁剪剔除了无关灯光、贴图与脚本，留下了“拔掉就变正常、留着就必红”的最小复现集。
- 列出了 3 至 5 个按概率排序的竞争假设，每一条都写成“如果 X 成立，做 Y 会消失/加剧”的可证伪句式。
- 修复后不仅复现转绿，还清除了所有带唯一前缀的 `[DEBUG-*]` 临时埋点。

## Where it fits

**角色**：随时可调用的专项入口匝道与独立诊断工具（On-ramp / Standalone）。

**相邻技能**：可承接 [triage](./triage.md) 确认后的 Bug 单，定位中会联动 [visual-feedback](./visual-feedback.md) 采图或用 RenderDoc MCP 抓帧；修完后若暴露出可预防的流程盲区，可交给 [retro](./retro.md) 固化为 [asset-validation](./asset-validation.md) 规则。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/diagnosing-bugs/SKILL.md)。
