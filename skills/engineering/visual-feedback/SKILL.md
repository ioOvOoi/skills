---
name: visual-feedback
description: "多模态视觉反馈与 MCP 实时编辑器验证闭环（UE 5.8+ Unreal MCP、Godot MCP、Blender MCP 及无头抓图四宫格自检）。当编写或修改 Shader、材质、3D 模型生成/减面拓扑、ComfyUI 贴图、程序化几何或场景灯光，需要避免“盲写代码”并亲眼核验编译与画面质量时自动启用。"
---

# Visual & Live-Editor Feedback Loop (多模态视觉与实时编辑器验证闭环)

在游戏技术美术领域，**没有经过编译器与画面检验的 Shader、材质脚本和几何生成代码默认都是坏的**。现代编码 Agent 具备多模态读图能力与 MCP（Model Context Protocol）实时工具桥接能力，本技能的核心使命就是**终结“盲写文本 -> 丢给人类进引擎看报错”的低效拉锯**。

详细桥接事务纪律与四端抓图方法见 [MCP-AND-CAPTURE-REF.md](MCP-AND-CAPTURE-REF.md)。

## 执行优先级阶梯

每当你完成了 Shader、材质构建脚本、Blender/Houdini 几何处理或 ComfyUI 贴图生成改动，按以下顺序尽可能在交给用户前完成自检：

### 第一梯队：使用已连接的 MCP 实时桥接（Live Editor MCP）

先检查当前环境是否提供了可用的 MCP 工具（如 `unreal-mcp`、`godot-mcp`、`blender-mcp`，以及用于渲染帧抓图与像素排查的 RenderDoc Bread MCP `bread` / `renderforge`）：
- 若已连接：遵循**先读后写、小步可逆**原则，实时触发编译/刷新，直接读取编辑器控制台日志（零报错容忍），并抓取视口截图读取自检。
- 若发现实验性 MCP 接口报错或引擎未启动：不要死磕阻塞，立即无缝降级到第二梯队。

### 第二梯队：命令行编译 + 自动离屏抓图 + 多模态读图自检

调用 `docs/agents/ta-stack.md` 中记录的引擎/DCC 命令行或 Python `Pillow`/`matplotlib` 预览脚本：
1. **编译/语法门禁**：确保 `.gdshader`、`.ush`、`.py`、`.vex` 通过编译器或无头加载零语法错误。
2. **输出视觉诊断图并亲自读图**：
   - 对于 **ComfyUI / 程序化贴图**：自动用 Python 生成一张 **`0.5 UV` 半周期错位平铺图 + ORM 各通道拆解拼图**，调用读图工具亲自查看正中央是否有十字接缝、Albedo 是否残留阴影、Roughness 对比度是否正常。
   - 对于 **Blender / Houdini 网格与 UV**：渲染或绘制多视角线框/法线/UV 展开覆盖率预览图，亲自读图检查轴向是否躺倒、法线是否发黑翻转、UV 是否有重叠撕裂。
   - 对于 **Godot / UE 材质与场景**：在标准 Lookdev Gym 触发离屏抓帧并读图核验。

### 第三梯队：结构化人机一秒验视清单（当纯无 GPU 沙盒确实无法渲染时）

只有在当前环境既无 MCP 也无本地 GPU 渲染可执行文件时，才交由人类进引擎查看，且必须明确给出**30 秒极速验视指引**：打开哪个测试场景、切换哪两个光照角度、重点看哪个边缘特征，并邀请用户若发现不对劲**直接截一张视口图拖进聊天框**（一张图胜过五百字描述），立即进入下一轮精准修正。
