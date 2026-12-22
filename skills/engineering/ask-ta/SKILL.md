---
name: ask-ta
description: 询问当前技术美术场景适合调用哪个技能或三档变速工作流路由。
disable-model-invocation: true
---

# Ask TA (技术美术三档变速工作流路由)

记不清每个技能的职责或担心流程太重时，直接调用本技能描述你手头要做的事。在向用户解释某个技能细节或建议跳过某一步前，先读取对应技能的 `SKILL.md`。

游戏技术美术的工作跨度极大：小到 15 分钟调一个溶解边缘发光，大到跨两周搭建“ComfyUI -> Houdini/Blender 自动拓扑烘焙 -> UE5/Godot”全自动资产流水线。**不要拿大炮打蚊子，按体量选择下面三档速度路由：**

## 速度一：⚡ 快车道（Quick Track，单点 Shader / 小脚本微调，< 30 分钟）

适用场景：写一个 40 行的 `.gdshader` 描边/溶解效果、写个 Blender 批量轴心归底小脚本、修一张 ComfyUI 贴图通道打包脚本。
- **不建 Spec、不拆 Tickets**，零文书负担：
  1. 用 **1 轮极简确认**核对目标引擎渲染器（如 Godot Forward+ vs Mobile）与关键参数范围；
  2. 自动遵循 **`/shader-lookdev`** 或 **`/dcc-comfy-pipeline`** 编写代码；
  3. 自动运行 **`/visual-feedback`**（优先通过 MCP 或无头命令编译 + 抓取视口/贴图四宫格诊断图多模态自检）与 **`/asset-validation`**，一步到位交付！

## 速度二：🛠️ 标准生产流（Standard Flow，母材质架构 / 正式插件 / 跨软件特性）

绝大多数核心日常需求（新建一套分层环境母材质、开发一个 DCC 导出+引擎自动装配插件、搭建一套角色受击特效管线）沿此主线推进：

0. **先查成熟实现**：设计前先查阅官方源码、示例与成熟开源实现（按需调用 `/research` 后台调研，核对版本、许可与适用性）。
1. **`/grill-with-docs`（工程内深度拷问）**：按设计树前沿分轮问透渲染路径、硬件帧预算、风格锚点、美术师暴露参数手感和极端边界，同时实时沉淀 `GLOSSARY.md` 与 `docs/adr/`。（无工程目录空手构思时改用 **`/grill-me`**。）
2. **可选支线：拿不准视觉手感或算法表现时先跑 `/prototype`**：
   - 若需跨目录建立隔离环境，用 **`/handoff`** 导出上下文；
   - 运行 **`/prototype`**：视觉/材质/贴图工作流走 **Lookdev 分支**（在 Lookdev Gym 同台切换 A/B/C 三变体对比视觉与 GPU 耗时）；工具规则走 **Pipeline Logic 分支**（无头脚本或单文件 HTML 可视化调试器）；
   - 胜出结论带回主线，原型留存在 `prototype/<name>` 分支备查。
3. **收敛与构建（单次会话 vs 跨多会话）**：
   - **单次会话装得下** -> 直接在当前窗口运行 **`/implement`**（保留完整拷问记忆）。
   - **跨多会话中等规模** -> 运行 **`/to-spec`** 合成为含帧预算与验收接缝的技术美术规格书，再跑 **`/to-tickets`** 拆为端到端“曳光弹”垂直切片单；随后每单跑 **`/implement`**（每单之间 `/clear`），或对纯代码/文本模块跑 **`/implement-spec`** 并发集成（编排层串行化触碰同一二进制资产的任务单）。
   - 构建全程自动激活 **`/shader-lookdev`**、**`/dcc-comfy-pipeline`**、**`/tdd`**、**`/asset-validation`** 与 **`/visual-feedback`**（多模态抓图自检），提交后自动运行 **`/code-review`** 双轴并行审查，发 PR 时套用 **`/pr`** 模板。
4. **`/retro`（会话环境复盘）**：收工清空前跑一次，把刚踩过的坑固化为自动校验规则或导航指针。

（阶段交界处的上下文 Continue / `/clear` / `/handoff` / `/compact` 决策树详见 [PHASE-BOUNDARIES.md](PHASE-BOUNDARIES.md)。）

## 速度三：🧭 迷雾开荒流（Wayfinder Flow，跨周大型管线重构 / 新渲染体系开荒）

适用场景：比如“全项目引入 AI 3D 白模 -> Houdini 自动重拓扑烘焙 -> UE5 Nanite/PCG 生态链”或“跨 PC 与移动端的自定义卡通渲染管线大迁移”，单次会话根本看不清全貌。
- 运行 **`/wayfinder`**：在追踪器上建立 `wayfinder:map` 决策地图，并发派发后台 **`/research`** 啃引擎源码与论文、按需跑 **`/prototype`** 实验，每次只拔掉一颗前沿决策钉子；待迷雾散尽后无缝移交 **`/to-spec`** 汇入标准生产流。

## 两大高频专项匝道

- **渲染伪影、掉帧卡顿、导出破面或打包崩溃** -> **`/diagnosing-bugs`**（强制先建立秒级变红闭环 + 假彩色探针/RenderDoc/Profiler 基线 + `/visual-feedback` 截图比对，最小化后再验证可证伪假设）。
- **美术报障与需求堆积** -> **`/triage`**；**母材质与工具库臃肿体检** -> **`/improve-codebase-architecture`**（生成可视化 HTML 前后对比报告）。

## 底层自动护航纪律与独立工具箱

- **自动护航（Model-invoked）**：`/shader-lookdev`（UE5/Godot 着色器与代码桥接）、`/dcc-comfy-pipeline`（Houdini/Blender/ComfyUI 深度联动与 AI 3D 清洗门禁）、`/visual-code-comments`（节点图思维的代码内嵌左脊柱流程图注释，亦可直接点名给难懂的旧代码加装流程图）、`/visual-feedback`（MCP 实时控制与多模态四宫格抓图自检）、`/asset-validation`（全链路资产与 Git LFS 防爆仓门禁）、`/codebase-design`（深模块设计）、`/domain-modeling`（术语与 ADR）、`/tdd`、`/code-review`、`/pr`。
- **独立工具箱**：`/research`（一手源码与论文后台调研）、`/grilling`（方案与设计压力测试拷问）、`/writing-for-agents`（编写或优化 `AGENTS.md` / `CLAUDE.md` / Skill 文档）、`/to-questionnaire`（向主美/主程发异步决策问卷）、`/wizard`（生成本机环境/MCP/密钥配置交互式终端向导）、`/teach`（多会话图形学/VEX/引擎私教）、`/wait-what`（大白话重讲）。
- **首次入场**：新工程先跑一次 **`/setup-ta-skills`** 自动探测引擎、DCC、ComfyUI、MCP 连接状态与 Git LFS 规则。
