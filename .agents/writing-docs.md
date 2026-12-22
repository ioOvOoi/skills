# 编写技能文档规范（`ioOvOoi/skills` `dev` 分支）

每个位于 `skills/engineering/` 与 `skills/productivity/` 主推分桶的技能，都必须在 `docs/<bucket>/<skill-name>.md` 拥有对应的面向人类读者的中文说明文档。`misc/`、`in-progress/` 与 `deprecated/` 不创建文档页。

文档不是 `SKILL.md` 的复制粘贴，而是帮人类读者用最低心智负担回答四个问题：它做什么、什么时候用、有哪些真实疑问、怎么一眼判断它跑对了。

## 链接与排版规则

- **使用仓库相对路径链接**：本分支在 GitHub 仓库内直接阅读，所有指向其他技能文档、源 `SKILL.md` 或仓库文件的链接均使用相对路径（如 `[ask-ta](./ask-ta.md)`、`[SKILL.md](../../skills/engineering/ask-ta/SKILL.md)`），禁止写裸反引号路径冒充链接，也禁止指向未托管的外部页面。
- **不写 H1 标题**：文件名即页面标识，直接从 `## What it does` 开始。
- **不写安装命令**：安装方式统一收口在顶层 [README.md](../README.md) 与 [.agents/install-block.md](./install-block.md)。
- **禁用破折号字符**：正文禁止使用 U+2014、U+2015 与 U+2E3A，统一改用冒号、括号、逗号或短横线。
- **分支与对比优先用表格或列表**：多选一触发边界、原型分支、状态枚举等结构用短表格或列表呈现，避免塞进长段落。

## 页面固定结构

按以下顺序组织每篇文档（无前提条件时可省略 `## Prerequisites`）：

1. **`## What it does`**：用一到两段简洁中文说明一句话职责，并以普通陈述句直接点明它的关键约束（是什么让它和默认行为不同）。
2. **`## When to reach for it`**：写明调用模式（`User-invoked` 仅手动输入 `/<name>`，或 `Model-invoked` 可手动也可自动触发），并给出触发边界与易混兄弟技能的对比表格或列表。
3. **`## Prerequisites`**（按需）：说明运行前需要的工作区文件、前置配置（如先运行 `/setup-ta-skills`）、依赖技能或本地引擎/DCC 工具。无依赖则整节省略。
4. **核心概念小节（可选，1 至 2 节）**：用该技能自己的主导词（如深度模块、曳光弹、紧反馈环、左脊柱流图、Lookdev Gym）解释为什么这么设计。
5. **`## Common questions`**：保留或提炼 2 至 3 个（热门技能可更多）读者真实会问的问题，每题加粗，答案直接给出取舍和实话。禁止用空洞套话凑数。
6. **`## It's working if`**：列举无需打开 `SKILL.md` 即可肉眼观察或验证的具体信号（产出物、约束行为、报错/指标变化）。禁止在多篇文档里复制粘贴同一组通用检查项。
7. **`## Where it fits`**：定位该技能在流程中的角色（主干步骤、一次性初始化、定期巡检、入口匝道、底层规范或独立工具），并相对链接到关键相邻技能与总路由 [ask-ta](../docs/engineering/ask-ta.md)。

## 归档页与历史命名

- 已移除或已被重命名替代的上游页面（如 `docs/engineering/ask-matt.md`、`docs/engineering/setup-matt-pocock-skills.md`、`docs/engineering/resolving-merge-conflicts.md`）保留在原地，在顶部用引用块标明 `Archived` 状态与替代技能。
- 主推活跃文档一律使用现名 `ask-ta` 与 `setup-ta-skills`。
- 维护任何技能新增、重命名或行为调整时，必须同步更新对应文档页与 [ask-ta](../skills/engineering/ask-ta/SKILL.md)。
