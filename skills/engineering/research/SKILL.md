---
name: research
description: "针对一手高可信技术信源（Epic/Godot 引擎源码与官方文档、图形 API 规范、SIGGRAPH/GDC 资料、DCC 官方 API）深入调研技术问题，并在仓库内生成带精确出处的 Markdown 报告。当用户需要查清引擎机制、渲染原理、API 细节或委派后台阅读任务时启用。"
---

# Research (一手引擎与图形技术调研)

技术美术最怕被过时的二手博客或论坛臆测带沟里去（例如把 UE4 早期的旧限制当成 UE5.5 的现状，或把 Godot 3 的 GLES 写法套到 Godot 4 Vulkan 渲染器上）。

启动一个拥有**全新上下文窗口的后台子智能体（Background Agent）**执行调研，不阻塞主会话当前进度：

1. **死磕一手信源（Primary Sources Only）**：
   - 本地或官方开源引擎源码（Unreal Engine `Engine/Shaders/Private/*.ush`、`Engine/Source/Runtime/Renderer/`；Godot `servers/rendering/`、`drivers/gles3` & `rd` 着色器源码）：**源码永远是最终真值**；
   - 官方当前对应版本文档与 Release Notes（Epic Developer Community / Unreal Python API Reference、Godot 4 Official Docs、Blender / SideFX Houdini 官方 API 文档）；
   - 权威图形学一手资料（Khronos Vulkan/glTF 规范、Microsoft DirectX 规范、SIGGRAPH / GDC 原始讲义与白皮书）。
   - 凡遇到二手文章的说法，必须顺藤摸瓜核实到上述一手出处。
2. **明确标注版本与平台前提**：每个结论必须写明适用的引擎版本与渲染后端（例如“仅在 Godot 4.3+ Forward+ 与 Mobile 支持，`gl_compatibility` 不支持”）。
3. **落盘带引用的单文件报告**：将调研结论、关键源码路径/公式与精确引用链接写成一份干净的 Markdown 文件。**优先遵循仓库既有的调研笔记目录约定**；若仓库尚无约定，则放入 `docs/research/` 或 `.scratch/research/` 等合理目录并在汇报中明确说明路径。
