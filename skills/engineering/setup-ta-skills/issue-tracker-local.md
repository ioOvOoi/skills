# 任务追踪器：本地 Markdown (`.scratch/`)

本仓库的规格书、任务切片与开荒地图以本地 Markdown 文件形式存放在 `.scratch/` 目录下（极适合个人 TA 研发、独立游戏项目、或主工程托管在 Perforce / Plastic SCM / Git LFS 下的场景）。

## 目录与文件约定

- 每个特性或管线专题独立一个子目录：`.scratch/<feature-slug>/`
- 规格书路径：`.scratch/<feature-slug>/spec.md`
- 实施任务单：每张单独立一个文件，路径为 `.scratch/<feature-slug>/issues/<NN>-<slug>.md`（从 `01` 开始按依赖顺序编号，严禁把所有单塞进同一个大文件）
- 分诊状态记录在文件顶部的 `Status:` 行（状态词见 `triage-labels.md`）
- 补充讨论与验收记录追加在文件底部的 `## Comments` 标题下
- 提示：可根据个人习惯决定是否将 `.scratch/` 加入 `.gitignore`（不入库做纯本地草稿，或入库跨设备同步）。

## 当技能要求“发布到任务追踪器”时

在 `.scratch/<feature-slug>/` 下创建对应的 Markdown 文件（目录不存在则自动创建）。

## 当技能要求“读取指定任务单”时

直接读取对应路径下的 `.md` 文件（用户通常会传入路径、特性名或任务编号）。

## Wayfinder 开荒地图操作约定

供 `/wayfinder` 使用：

- **地图主文件 (Map)**: `.scratch/<effort>/map.md`（包含 Destination / Notes / Decisions so far / Not yet specified / Out of scope）。
- **子决策单 (Child ticket)**: `.scratch/<effort>/issues/NN-<slug>.md`，从 `01` 起编号，正文为待拍板的问题。顶部 `Type:` 行记录类型（`research` / `prototype` / `grilling` / `task`）；`Status:` 行记录 `open` / `claimed` / `resolved` / `out-of-scope`。
- **阻塞依赖 (Blocking)**: 顶部 `Blocked by: NN, NN` 行；当所列编号全部为 `resolved` 时该单自动解锁。
- **前沿查询 (Frontier)**: 扫描 `.scratch/<effort>/issues/` 中状态为 `open` 且所有前置阻塞单均已 `resolved` 的文件，按编号取第一张。
- **认领 (Claim)**: 开始工作前先将 `Status:` 改为 `claimed` 并保存。
- **结单 (Resolve)**: 在文件底部 `## Answer` 下写入最终决策与依据，将 `Status:` 改为 `resolved`，随后在 `map.md` 的 `## Decisions so far` 下追加一行摘要与相对链接指针。
