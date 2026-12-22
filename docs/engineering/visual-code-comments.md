## What it does

`visual-code-comments` 用技术美术熟悉的“节点连线图”思维来组织代码注释：在复杂 Shader、Houdini VEX、跨软件管线脚本与引擎核心模块顶部嵌入清爽的**左脊柱开放式信号流程图**，标清坐标空间、值域、通道打包与错误出口，并在正文配上 `[1]`、`[2]` 阶段锚点。

它也支持独立“无损加装模式”（Retrofit Mode）：当你把一段难懂的 AI 生成代码或历史祖传代码交给 `/visual-code-comments <路径>` 时，它只增补注释与分段空行，**绝不顺手改动任何一行计算公式、变量名或逻辑行为**。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/visual-code-comments <文件路径或代码段>` 给现成代码补流程图，也会在编写多阶段 Shader、VEX、DCC 管线脚本或 GDScript/C++ 核心模块时自动启用。

| 位置或需求 | 是否画流图 |
| --- | --- |
| 完整 `.gdshader` / `.ush` / `.usf`、核心着色函数、VEX Wrangle | 必画（5 至 14 行左脊柱流图） |
| `>= 3` 阶段或含跨软件转换、降级分支的 Python / GDScript / C++ 核心函数 | 必画 |
| 5 至 10 行简单辅助函数、Getter/Setter、纯数据结构 | 严禁画框图，保持克制 |
| 想给难懂但能跑的旧代码加注释 | 手动调用 Retrofit 模式（零行为变更） |

## Prerequisites

无特殊环境依赖。各类语言（GLSL/HLSL/VEX/Python/GDScript）的标准流图排版模板见 [FLOW-TEMPLATES.md](../../skills/engineering/visual-code-comments/FLOW-TEMPLATES.md)。

## 为什么是“左脊柱”而不是方框？

中英文混排时，全角汉字与半角英文标识在不同编辑器和终端字体里的宽度比例不一致，四面封死的 ASCII 矩形框右边框几乎必然歪斜。改用左脊柱开放式结构（`│`、`├─>`、`└─>`、`▼`）或水平箭头链，去掉右边框，在任何字体下都严格对齐。

同时，连线上的文字只写代码字面看不出的契约（`Local`/`World`/`Tangent` 空间、`[0..1]`/`[-1..1]`/HDR 值域、`R:AO | G:Rough | B:Metal`、`Linear`/`sRGB`、单位 `cm`/`m` 与异常退出路径），行内注释只写 **Why**（例如“下限锁 `0.04` 防止 GGX 分母在光滑表面产生 NaN”），彻底清零复读机废话。

## Common questions

**用 `/visual-code-comments` 给旧代码补注释时，它发现了疑似 Bug 怎么办？**

严禁暗改！Retrofit 模式的硬约束是零行为变更。它必须在疑似问题行旁留下醒目的 `// [TA-NOTE 疑似隐患]: ...` 注释，并在回复里单独提醒你决定是否另开任务修复。

**以后修改了带流程图注释的 Shader 或脚本，只改代码不改图可以吗？**

绝对不行。过期的错误地图比没有地图更害人。凡是修改了带流图的函数或着色器，必须同步更新顶部的阶段拓扑、空间/通道标注与编号锚点。

**为什么不能每个函数顶部都放一张图？**

如果连三行工具函数都挂着 8 行流程图，真正复杂的管线入口反而被噪音淹没。只在真正需要建立空间心智地图的多阶段节点画图，且控制在 5 至 14 行。

## It's working if

- 所有流程图都采用左脊柱或水平箭头链，没有四面封死的 ASCII 矩形框，中英文混排依然对齐。
- 顶部图里出现的 `[1]`、`[2]` 阶段编号都能在下方正文里找到对应路标，且图中标明了坐标空间、数值范围或贴图通道契约。
- 正文里没有“把变量加 1”这类复读机行内注释，保留下来的每句行内注释都在解释原因或物理边界。
- Retrofit 模式下运行 `git diff`，除注释和分段空行外没有任何可执行代码行被修改。

## Where it fits

**角色**：底层可读性与维护纪律（Model-invoked Reference），兼可独立调用的“旧代码加装导航图”工具。

**相邻技能**：被 [shader-lookdev](./shader-lookdev.md) 与 [dcc-comfy-pipeline](./dcc-comfy-pipeline.md) 主动联动调用；与 [writing-for-agents](../productivity/writing-for-agents.md) 目标不同，本技能写给人类看懂节点拓扑，后者写给 Agent 消费指令。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/visual-code-comments/SKILL.md)。
