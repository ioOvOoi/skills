## What it does

`visual-feedback` 建立多模态视觉验证闭环，打通实时编辑器 MCP（UE 5.8+ `Unreal MCP`、Godot MCP、Blender MCP、RenderDoc Bread MCP）、无头命令行离屏抓图以及结构化人工 30 秒验视清单，终结 Agent 写完 Shader、几何或贴图却“自己看不见结果”的盲写拉锯。

它的核心约束是**无检验默认视为坏代码，按三梯队优雅降级**：有 MCP 先走实时编译与抓图；MCP 不可用或报错立刻降级到第二梯队离屏诊断图并亲自读图；只有在纯无 GPU 沙盒里才退回第三梯队结构化验视指引。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/visual-feedback`，也会在完成 Shader、材质脚本、3D 减面/拓扑、ComfyUI 贴图、程序化几何或灯光改动后自动触发。

| 场景 | 选用技能 |
| --- | --- |
| 改完视觉或几何产物后需要编译校验并亲自读图核验 | `visual-feedback` |
| 需要深入定位已发现渲染伪影或掉帧的底层根因 | [diagnosing-bugs](./diagnosing-bugs.md) |
| 需要对比三套候选美术方案并记录 GPU 耗时 | [prototype](./prototype.md)（Lookdev 分支） |

## Prerequisites

- 各端 MCP 事务纪律与离屏抓图命令详见 [MCP-AND-CAPTURE-REF.md](../../skills/engineering/visual-feedback/MCP-AND-CAPTURE-REF.md)。
- 实时 MCP 桥接状态与本地引擎/DCC 可执行路径建议先通过 `/setup-ta-skills` 记录在 `docs/agents/ta-stack.md`。

## 三梯队反馈阶梯

| 梯队 | 条件 | 做法 |
| --- | --- | --- |
| 第一梯队：Live Editor MCP | 已连接 `unreal-mcp` / `godot-mcp` / `blender-mcp` / `bread` | 先读后写、小步可逆，实时触发编译、读取零报错日志并抓取视口图 |
| 第二梯队：无头编译 + 诊断图 | MCP 断开或报错（例如 UE 5.7 无官方 Unreal MCP） | 命令行语法/编译门禁 + 生成诊断图（贴图 `0.5 UV` 错位平铺图与 ORM 拆解图、网格线框/法线/UV 图、Lookdev Gym 2x2 四宫格）并调用读图工具自检 |
| 第三梯队：30 秒人工验视清单 | 纯无 GPU 沙盒且无可用引擎执行环境 | 明确写清打开哪个关卡/场景、切换哪两个光照角度、盯住哪个边缘特征，引导用户必要时截图拖回对话 |

## Common questions

**实验性编辑器 MCP 连不上或报错时，Agent 会卡在那里一直重试吗？**

不会。本技能强制要求遇阻立即降级到第二梯队离屏命令与 Python `Pillow` / `matplotlib` 诊断图，或者明确进入第三梯队。注意 Windows 上 UE 5.7 没有官方 `Unreal MCP`，此时应直接使用无头抓图或 RenderDoc MCP，不要空转重试。

**为什么要做 `0.5 UV` 错位平铺图而不是直接看原贴图？**

直接肉眼看一张正方形贴图很难发现边缘接缝；把贴图在 UV 上平移 `(0.5, 0.5)` 后，原本的四条接缝会集中到图像正中央形成十字线，任何亮度跳变或纹理错位都能一眼抓出来。

**只过了编译、没看截图，算不算通过 `visual-feedback`？**

不算。编译通过只能证明语法合法，查不出法线绿通道反相、Albedo 过曝残留阴影或误开 `sRGB` 的油腻感。若当前环境确实无法渲染出图，必须坦诚标注“仅完成编译，画面未验证”并附上 30 秒人工验视清单。

## It's working if

- 回复里包含真实的编译/控制台检查结果（零报错），而不是“应该能编译通过”。
- 针对贴图、网格或材质输出了对应诊断图（错位平铺图 / ORM 拆解 / 多视角线框与法线 / 2x2 四宫格）并基于图像内容指出了实际缺陷或确认通过。
- 在无 MCP 或无 GPU 环境下没有无限重试报错接口，而是迅速降级到下一梯队并交代了具体未验证项与验视步骤。

## Where it fits

**角色**：多模态验证闭环（Model-invoked Reference）。

**相邻技能**：是 [shader-lookdev](./shader-lookdev.md) 与 [dcc-comfy-pipeline](./dcc-comfy-pipeline.md) 的收尾自检搭档，也为 [pr](./pr.md) 的 Evidence 章节提供前后对比截图，同时在 [diagnosing-bugs](./diagnosing-bugs.md) 中充当视觉证据采集通道。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/visual-feedback/SKILL.md)。
