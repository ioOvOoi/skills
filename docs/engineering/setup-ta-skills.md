## What it does

`setup-ta-skills` 是一次性的工程初始化技能，用来把当前游戏工程、DCC 插件仓或 ComfyUI 工具仓的环境契约落盘到 `docs/agents/`。它会先自动探测引擎（UE5 / Godot 4）、DCC（Houdini / Blender）、ComfyUI、MCP 实时桥接状态以及 Git + Git LFS 规则，再经你分段确认后写入配置文件。

它是提示驱动的交互初始化，不是盲写脚本：在改写任何文件（包括合并更新 `.gitattributes`、`.gitignore` 或 `CLAUDE.md` / `AGENTS.md` 导航块）之前，会先展示扫描结论和推荐默认值等你确认，绝不会粗暴覆盖已有自定义规则。

## When to reach for it

**调用模式**：User-invoked。只能由你手动输入 `/setup-ta-skills` 触发，其他技能无法替你自动运行。

- 每个新仓库首次使用 [to-spec](./to-spec.md)、[to-tickets](./to-tickets.md)、[triage](./triage.md) 或 [wayfinder](./wayfinder.md) 之前运行一次。
- 下游技能开始乱猜追踪器位置、找不到无头引擎路径，或仓库升级了模板版本出现漂移时重新运行一次（也可直接附带一句“仅核对漂移，先别改写”）。

## Prerequisites

需要在目标工程根目录内运行，并且允许写入以下文件：

| 产出文件 | 用途 |
| --- | --- |
| `docs/agents/ta-stack.md` | 引擎/DCC/ComfyUI 无头命令行路径、二进制资产读写红线、Lookdev Gym 与帧预算 |
| `docs/agents/issue-tracker.md` | 本地 `.scratch/` Markdown、GitHub Issues 或 GitLab Issues 读写契约 |
| `docs/agents/domain.md` | `GLOSSARY.md` 与 `docs/adr/` 目录布局约定 |
| `docs/agents/triage-labels.md` | 仅当安装了 `triage` 技能时生成，映射五态分诊标签 |
| `.gitattributes` / `.gitignore` | 可选合并补充，基于 [gitattributes-ta.template](../../skills/engineering/setup-ta-skills/gitattributes-ta.template) 与 [gitignore-ta.template](../../skills/engineering/setup-ta-skills/gitignore-ta.template) |

## 四段式体检与落盘

运行按四段确认推进：分段 A 确认技术美术栈与 Git LFS 防爆仓规则（重点排查 `.uasset` / `.blend` / `.hip*` 漏配 LFS，以及 `.safetensors` / `Saved/` / `.godot/` 误提交风险）；分段 B 选择任务追踪器（单人/小团队优先推荐零依赖的本地 `.scratch/`，或 GitHub / GitLab）；分段 C 确认分诊标签；分段 D 确认单上下文还是多上下文 `GLOSSARY-MAP.md`。

## Common questions

**必须使用 GitHub Issues 吗？没有远程仓库的本地工程怎么办？**

不需要。模板内置了本地 `.scratch/` Markdown（无远端也能完整使用）、GitHub Issues 与 GitLab Issues 三套一等方案。使用 Jira 等其他追踪器的团队可以在模板基础上自建 `docs/agents/issue-tracker.md`，上游不维护额外内置模板。

**Windows 上 `UnrealEditor-Cmd`、`blender`、`hython` 不在 `PATH` 里怎么办？**

扫描阶段会检查常见安装目录，找不到时会明确向你询问绝对路径，然后写入 `docs/agents/ta-stack.md`。另外注意 UE 5.7 没有官方 `Unreal MCP`（需要 5.8+），届时配置会回退记录第二梯队无头抓图或 RenderDoc MCP。

**它会帮我在 GitHub 上自动创建分诊和 wayfinder 标签吗？**

不会。`docs/agents/triage-labels.md` 只记录角色名与你追踪器标签字符串的映射关系，不会调用 `gh label create`。首次在全新 GitHub 仓库跑 [wayfinder](./wayfinder.md) 或 [triage](./triage.md) 前，需要提前手工建好对应标签。

## It's working if

- `docs/agents/ta-stack.md`、`docs/agents/issue-tracker.md`、`docs/agents/domain.md` 已落盘，且填写的命令行路径、Lookdev Gym 与远程追踪器地址都是当前机器和仓库真实存在的。
- 如果你同意补齐 Git LFS，`.gitattributes` 与 `.gitignore` 只增量合并了缺失条目，原有自定义规则完整保留，也没有误忽略 `*.import` 或 `*.uasset`。
- `CLAUDE.md` 或 `AGENTS.md` 中只新增了精简的 `## Agent skills` 指针块，没有塞进整段规范正文。
- 之后再运行 `/to-tickets` 或 `/triage`，Agent 不再追问任务该发到哪里。

## Where it fits

**角色**：工程级一次性初始化（Run-once Setup），为整个工程流提供只读契约。

**直接消费方**：[to-spec](./to-spec.md)、[to-tickets](./to-tickets.md)、[triage](./triage.md) 与 [wayfinder](./wayfinder.md) 强依赖它生成的追踪器配置；[shader-lookdev](./shader-lookdev.md)、[asset-validation](./asset-validation.md) 与 [dcc-comfy-pipeline](./dcc-comfy-pipeline.md) 会按需读取 `ta-stack.md`。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/setup-ta-skills/SKILL.md)。
