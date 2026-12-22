# Game TA Skills (ioOvOoi/skills)

一套面向游戏技术美术（Unreal Engine 5、Godot 4、Shader 视觉开发、DCC 至引擎资产管线及编辑器工具链）的 AI Agent 工程技能集，通过 `/setup-ta-skills` 生成的仓库配置消费项目上下文。

## 核心术语

**Issue tracker（任务追踪器）**:
承载项目任务单、规格书与 Bug 的载体：可以是本地仓库内的 `.scratch/` Markdown 目录（最适合个人独立开发、美术管线验证或 Perforce 协作工程），也可以是 GitHub Issues、GitLab Issues 或 Jira/Linear。
_Avoid_: backlog manager, 待办池后台

**Issue（任务单）**:
追踪器中的最小跟踪单元：一个渲染 Bug、一条资产管线切片任务或一份技术美术规格书。

**Decision ticket（决策单）**:
`wayfinder` 开荒地图中的子任务单（挂载于 `wayfinder:map` 下）：它承载的是一个**待拍板的技术或美术管线问题**，产出是明确决策而非直接合并的生产代码。

**Triage role（分诊状态角色）**:
分诊状态机赋予任务单的标准状态标签（`needs-triage`、`needs-info`、`ready-for-agent`、`ready-for-human`、`wontfix`），通过 `docs/agents/triage-labels.md` 映射为追踪器中的真实标签。

**Lookdev Gym（标准校准测试场）**:
在 UE5（如 `L_Proto_*` / `L_Gym_*`）或 Godot 4（如 `proto_*.tscn` / `gym_*.tscn`）中专门搭建的隔离测试场景，包含标准灰球/金属球/色卡、多角度极端光照与固定测试机位，用于材质/VFX 变体对比、视觉验收与 GPU 耗时基线测量，不污染正式游戏关卡。

**TA Stack Config（技术美术栈配置）**:
由 `/setup-ta-skills` 写入 `docs/agents/ta-stack.md` 的项目环境契约，记录当前工程使用的引擎版本、无头命令行路径、二进制资产读写红线（如严禁文本篡改 `.uasset`）以及目标硬件帧耗时/变体预算。
