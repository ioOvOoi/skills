---
name: grill-with-docs
description: 针对技术美术方案或工具需求进行深度设计树拷问，同时在对话中实时维护项目的 GLOSSARY.md 术语表与 docs/adr/ 决策记录。
disable-model-invocation: true
---

先读取 `docs/agents/ta-stack.md`（若存在）了解当前项目的引擎（UE5 / Godot 4 / DCC）、目标渲染器与资产红线；随后连续调用两次 Skill 工具，分别加载 `"grilling"` 与 `"domain-modeling"`。

在针对 Shader、材质体系、VFX、PCG 或资产管线展开拷问时，确保设计树覆盖技术美术特有的关键分支（凡能自己从工程配置里查到的事实自己去查，只把真正的取舍决策抛给用户）：
- **目标渲染路径与平台约束**（Forward+ / Deferred / Mobile、Lumen/Nanite 兼容性、半精度限制）
- **美术师工作流与暴露参数手感**（谁来调参数？期望调几个语义滑条？默认贴图缺失时怎么回退？）
- **性能与变体预算**（贴图采样上限、是否允许新增 Static Switch、逐实例差异走 Custom Primitive Data / `instance uniform` 还是其他通道？）
- **极端边界表现**（近景特写 vs 远景 Mip 退化、强逆光掠射角、大世界坐标精度、TAA/TSR 运动矢量拖影、DCC 导出比例与顶点色通道占用）
