---
name: to-spec
description: "将当前对话中的技术美术方案直接合成为结构化规格书并发布到任务追踪器：不再重复采访，专注提炼已敲定的设计、性能预算与验证接缝。"
disable-model-invocation: true
---

# To TA Spec (生成技术美术规格书)

本技能将当前对话上下文与工程调研结论直接合成为一份可执行的技术美术规格书。**不要再重新拷问用户**，只做精准提炼与落盘。

若尚未配置任务追踪器与技术美术栈，提示用户先运行 `/setup-ta-skills`。

## 执行流程

1. 若尚未查看当前工程相关目录，快速确认相关模块现状；全文严格采用 `GLOSSARY.md` 术语，遵守 `docs/adr/` 与 `docs/agents/ta-stack.md` 中的资产红线。
2. **锁定验证接缝（Verification Seams）并请用户点头确认**：
   - **自动化验证接缝**（适用于管线脚本、资产校验器、程序化几何/数据模块、Shader 无头编译检查）：优先复用工程已有的最高层公共接口接缝，接缝越少越精越好。
   - **视觉与 GPU 预算验收接缝**（适用于 Shader / 材质 / VFX / 渲染效果）：明确在哪个 **Lookdev Gym（校准测试场）** 的哪几档光照/机位下验收，以及客观性能红线（采样次数、静态开关数、目标平台耗时基线）。
3. 用户确认验证接缝后，按下方模板写出规格书并发布到配置好的任务追踪器（例如本地 `.scratch/<feature-slug>/spec.md` 或 GitHub/GitLab Issue），打上 `ready-for-agent` 状态标签。

<spec-template>

## 问题背景与美术痛点 (Problem Statement)

从美术师、关卡制作者、玩家视觉体验或构建管线的视角，陈述当前面临的具体痛点。

## 解决方案概览 (Solution)

从使用者（美术团队 / 运行时表现）视角描述交付后的工作流与最终视觉/工具形态。

## 目标环境与性能预算 (Engine & Performance Budget)

- **目标引擎与渲染路径**: （如 UE 5.5 Deferred DX12 / Godot 4.3 Forward+ & Mobile Vulkan / Blender 4.2 -> Engine）
- **GPU / 内存 / 变体预算**: （贴图采样数上限、通道打包格式如 ORM、Static Switch 增减指标、逐实例传参方式、目标帧耗时或面数/骨骼上限）
- **资产读写边界**: （涉及哪些代码、Shader Include、Python/GDScript 工具或材质参数契约）

## 用户故事清单 (User Stories)

覆盖所有交互角色（如环境美术师、角色美术师、特效师、技术美术、构建管线/目标硬件）的完整编号列表：

1. 作为一名 `<角色>`，我希望 `<能力/参数/自动化环节>`，以便 `<美术效率或画面/性能收益>`。

（示例：`1. 作为一名环境美术师，我希望在岩石材质实例中仅通过 Wetness 和 PuddleLevel 两个滑条控制雨天湿润度，以便无需手动调整粗糙度曲线和漫反射压暗也能保持物理能量守恒。`）

## 实现决策 (Implementation Decisions)

列出已拍板的技术决策：
- 将新建或修改的模块（深模块划分）及其对外公共接口 / 美术参数组契约
- 坐标空间、顶点色通道分配、贴图通道打包或中间数据交换格式（JSON / glTF / FBX / Custom Primitive Data）
- 历史资产兼容与迁移策略（如默认值回退、CoreRedirectors、UID 保持）

注意：**不要**写死易过期的具体行号或大段生产代码。唯一例外：若此前 `/prototype` 原型已经验证了一段比文字更精确的核心公式、状态转移表或数据结构定义，只把最浓缩的决策片段内联在此并注明源自原型。

## 验证与验收策略 (Verification & Seams)

- **自动化测试接缝**: 哪些管线/算法/校验模块需要走无头自动化测试（测外部行为，不测内部私有细节）及工程内参考先例
- **Lookdev Gym 视觉与 Profiler 验收标准**: 极端光照角度、运动/远景退化检查项、RenderDoc / Shader Complexity / Visual Profiler 达标判据

## 明确不做 (Out of Scope)

划清本次规格明确排除的相邻特性，防止开发途中范围蔓延。

## 补充说明 (Further Notes)

其他跨工种协作注意事项。

</spec-template>
