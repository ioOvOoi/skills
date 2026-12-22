---
name: implement
description: "基于规格书或单张任务单完成技术美术代码、Shader 或管线工具开发，驱动自动化校验与双轴审查闭环。"
disable-model-invocation: true
---

# Implement (执行单张技术美术任务单)

根据用户指定的规格书或任务单完成构建与验证。

1. **对齐上下文与安全红线**：
   - 若用户传入了任务单编号或路径，先从任务追踪器读取该任务单及其关联的规格书，复述任务标题确认无误后再动手（有歧义先问）。
   - 必读 `docs/agents/ta-stack.md`（若存在）、`GLOSSARY.md` 与相关 `docs/adr/`。**严格遵守二进制资产红线**：绝不直接文本编辑 `.uasset` / `.umap`；修改 Godot `.tscn` / `.tres` 时严禁破坏 `uid://` 与 `ext_resource` ID 映射。

2. **按任务性质加载对应的专业纪律技能**：
   - 涉及管线脚本、编辑器工具内核、程序化数据/几何逻辑 -> 调用 Skill 工具加载 `"tdd"`，在事先约定的公共接口接缝处按垂直切片先红后绿推进；
   - 涉及资产导入规范或自动化检查器 -> 调用 Skill 工具加载 `"asset-validation"`；
   - 涉及 `.gdshader`、`.gdshaderinc`、`.ush`、`.usf` 或材质节点生成脚本 -> 调用 Skill 工具加载 `"shader-lookdev"`，逐项核查坐标空间、数值防 NaN 保护、通道线性 sRGB 与变体预算；
   - 涉及 Houdini (`hou`/VEX/HDA)、Blender (`bpy`/`bmesh`)、ComfyUI API 工作流或跨软件模型贴图导出与 Git LFS 规则 -> 调用 Skill 工具加载 `"dcc-comfy-pipeline"`；
   - 编写多阶段 Shader、VEX 或复杂管线核心代码时 -> 调用 Skill 工具加载 `"visual-code-comments"`，在头部内嵌清晰的左脊柱信号/数据流程图与阶段锚点，方便人类一眼读懂（若修改了已有带流图的代码，必须同步更新流图）；
   - 凡产出或改动视觉画面、Shader、生成贴图或 3D 网格拓扑 -> 调用 Skill 工具加载 `"visual-feedback"`，优先使用已连接的 MCP 或无头抓图生成诊断图进行多模态自检，杜绝盲改交付。

3. **高频运行快速反馈**：
   - 开发过程中高频运行语法/类型检查、单文件测试以及 `docs/agents/ta-stack.md` 中记录的无头引擎校验命令（如 `godot --headless` 或 `UnrealEditor-Cmd` Python/编译检查），结束前完整跑一遍相关测试集。
   - 若包含需要在引擎视口内人工确认的 Lookdev 视觉项或二进制生成脚本，清晰列出你已自动验证通过的硬指标，以及请用户在 Lookdev Gym 中一眼核验的检查点。

4. **提交并运行双轴审查**：
   - 将本次干净的改动提交到当前分支（检查 `git status` 与 `git lfs status`，确认新增二进制文件均受 Git LFS 追踪，且未误提交 `.safetensors`、`*.blend1`、`backup/*.hip*`、`.godot/`、`Intermediate/`、`Saved/` 或临时调试文件）。
   - 调用 Skill 工具加载 `"code-review"`，对本次会话产生的提交跑一次 Standards + Spec 双轴并行审查，并将审查发现的问题修复后补充提交。
