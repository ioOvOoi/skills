---
name: improve-codebase-architecture
description: 扫描 Shader 库、母材质分层、DCC 脚本与引擎工具链中的架构摩擦和深化机会，生成可视化 HTML 前后对比报告，并针对选定项拷问重构方案。
disable-model-invocation: true
---

# Improve Codebase & Pipeline Architecture (技术美术架构巡检与深化)

主动挖掘工程中的架构摩擦并提出**模块深化机会（Deepening Opportunities）**：把散乱的浅层材质函数、绑死在编辑器 UI 里的批处理脚本、耦合泄漏的管线代码收拢为窄接口、易验证、对 AI 与人类都好导航的深模块。

执行前先加载基础架构词汇与项目契约：
- 调用 Skill 工具加载 `"codebase-design"` 获取统一词汇（**module**、**interface**、**depth**、**seam**、**adapter**、**leverage**、**locality**）与删除测试原则。
- 读取 `GLOSSARY.md`、`docs/adr/` 与 `docs/agents/ta-stack.md`，尊重既有 ADR 决策，不在报告中反复翻旧账。

## 执行流程

### 1. 聚焦热点并有机探索 (Explore)

**先定范围再扫描（YAGNI）**：重构只有在经常变动的热点区域才赚得回成本。
- 若用户点名了具体子系统（如“看看我们的地形/植被 Shader 库”或“扫一下 `Plugins/TA_AssetTools` / `addons/ta_pipeline`”），直接聚焦该区域。
- 若未点名，先查看 `git log --oneline -n 80` 找出近期频繁修改、反复修 Bug 的热点目录（如 `.ush`/`.usf`、`.gdshader*`、`Plugins/`、`addons/`、`Tools/`、`Source/`）。

启动一个拥有全新上下文窗口的子智能体实地走读代码与 Shader 文件，重点记录真实产生摩擦的位置：
- 理解一个材质特性或导出规则时，是否需要在七八个细碎的透传文件/函数之间来回横跳？
- 哪些母材质或 Shader Include 接口过于臃肿，把底层数学中间量和静态开关全漏给了下游实例？
- 哪些纯函数只是为了可测性被硬拆出去，而真正的 Bug 却藏在它们的调用方式里（缺乏局部性 **locality**）？
- 哪些资产批处理或校验逻辑被死死锁在 `EditorUtilityWidget`、Slate 界面或 Godot `EditorPlugin` 按钮回调里，导致无法命令行无头运行（零可测性）？
- DCC 导出脚本与引擎导入脚本之间是否硬编码了散落各处的魔法路径前缀、通道序号或命名正则（缺乏单一真值接缝）？

对每个可疑浅层结构应用**删除测试**：合并或删掉这层中间包装，复杂度是收敛进一处了，还是散落到到处都是？

### 2. 生成可视化 HTML 架构诊断报告

在操作系统临时目录（`$TMPDIR`，回退 `/tmp` 或 Windows `%TEMP%`）生成单文件自包含 HTML：`<tmpdir>/ta-architecture-review-<timestamp>.html`（不污染工程目录），尝试自动用系统默认浏览器打开（Windows `start`、macOS `open`、Linux `xdg-open`）并把完整路径发给用户。

报告采用 **Tailwind CDN + Mermaid CDN + 手绘 CSS/SVG 模块深度剖面图**（完整模板与视觉规范见 [HTML-REPORT.md](HTML-REPORT.md)）。每张候选卡片清晰展示：
- **涉及文件 / 模块路径**
- **当前痛点（一句话直击摩擦或性能/维护隐患）**
- **深化方案（一句话说明如何收拢接口与移动接缝）**
- **收益点（从局部性 Locality、杠杆率 Leverage、变体/可测性角度列出 <= 3 条短句）**
- **Before / After 并排结构对比图**
- **推荐强度徽章**（`强烈推荐 Strong` / `值得探索 Worth exploring` / `远期备选 Speculative`）

报告末尾附上 **首选切入建议（Top Recommendation）**。仅当某个候选方案带来的真实摩擦大到值得重审既有 ADR 时，才在卡片中标出 ADR 冲突警告（如“与 ADR-0007 冲突，但值得重审，因为……”），不要把 ADR 禁止的每个理论重构都罗列出来。此阶段**不要**提前写出具体函数签名代码，展示完报告后直接问用户：“你想先挑哪一个候选点深入推演？”

### 3. 拷问与词汇沉淀闭环

用户选定候选点后，连续调用两次 Skill 工具加载 `"grilling"` 与 `"domain-modeling"`，围绕真实约束、引擎兼容性、美术师现有资产迁移成本（是否需要 CoreRedirectors 或 Expand-Contract 过渡）以及新接缝形态展开拷问：
- 对敲定的新概念或澄清的歧义词，实时更新 `GLOSSARY.md`；
- 若用户因深层生产约束否决了某个看似合理的重构（例如“发版封包期严禁改动顶层母材质 GUID”），主动询问是否将其记入 `docs/adr/`，以免下次架构巡检重复提议；
- 若想对比多套不同接口设计，使用 `codebase-design` 中的 Design-It-Twice 并行子智能体模式。
