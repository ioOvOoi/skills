## What it does

`teach` 把当前空目录变成一个**跨会话的状态化私教工作区**，帮你系统攻克图形学数学、PBR 光学、HLSL/GLSL、UE5 RDG/PCG、Godot `RenderingDevice` 或 Houdini VEX 等专题。它会维护学习目标、权威资源清单、学习进度记录以及统一排版的 HTML 交互讲义与速查表。

它的关键约束是**先访谈摸底、先攒一手参考再出课，且通过磁盘文件跨会话延续**：新窗口里只需说一句“下一课”，它就能接着上次掌握程度继续推进，不会每次失忆从零重讲。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/teach` 触发，建议专门新建一个独立学习目录运行。

| 需求 | 选用技能 |
| --- | --- |
| 想长期掌握一个知识体系并保留讲义与练习记录 | `teach` |
| 只需要一次带精确引用的技术事实查证报告 | [research](../engineering/research.md) |
| 只是对话里上一条解释没听懂 | [wait-what](./wait-what.md) |

## Prerequisites

- 需要一个可写的专用学习目录（首次进入会按附带模板建立目标、资源与记录文件：[MISSION-FORMAT.md](../../skills/productivity/teach/MISSION-FORMAT.md)、[RESOURCES-FORMAT.md](../../skills/productivity/teach/RESOURCES-FORMAT.md)、[LEARNING-RECORD-FORMAT.md](../../skills/productivity/teach/LEARNING-RECORD-FORMAT.md)）。

## Common questions

**第一次开课它默认假设我已经懂很多术语，怎么办？**

因为首节还没有学习记录，它只能凭开场描述推断起点。最有效的办法是在第一句话里直白写明你的已知基础和薄弱点；讲义一旦超纲或太浅，立刻当面指出，修正会被写进 `learning-records/`，下一课就会自动校准难度。

**如果讲义里带选择题，为什么正确选项经常都落在 A？**

纯靠提示词约束模型均匀随机排选项往往失效。如果有自测需求，可以在工作区 `assets/` 的共享组件里加一段渲染时随机洗牌选项的脚本，彻底避开位置偏好。

**它会不会自动安排间隔复习，或主动告诉我“该停课去写实战项目了”？**

不会。目前没有日历/Anki 式调度，也不擅长自己判断结业时机。如果你想复习旧课或改做实操练习而非继续学新概念，直接口头要求即可。

## It's working if

- 在空目录第一次启动时，它先访谈你的学习目标和现有基础，而不是上来就扔出一份大讲义。
- `RESOURCES.md` 先沉淀了权威一手资料，每节讲义内的核心结论都附带出处链接并推荐至少一份必读原文。
- 新开一个会话回到该目录说“下一课”，它能读出已有学习记录并避开你已经掌握的内容；各节 HTML 讲义共享 `assets/` 统一样式表。

## Where it fits

**角色**：跨会话独立学习工具（Standalone，不进入研发交付链）。

**相邻技能**：常与 [handoff](./handoff.md) 配合（设计途中遇到不熟的渲染原理，先切到学习目录用 `/teach` 吃透再回去）；若只需查清事实并写引用文档，改用 [research](../engineering/research.md)。总路由见 [ask-ta](../engineering/ask-ta.md)，源定义见 [SKILL.md](../../skills/productivity/teach/SKILL.md)。
