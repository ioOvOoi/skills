# Game Technical Art Skills (`dev` 分支)

专为**游戏技术美术（Technical Artist）**深度改造的 AI Agent 工程工作流技能集，全面适配你的完整技术美术主力栈：**Unreal Engine 5**、**Godot 4**、**Houdini (VEX / HDA / `hython` / VAT)**、**Blender (`bpy` / Geometry Nodes / 无头批处理)**、**ComfyUI（API 工作流自动化与 PBR 贴图管线）**、**HLSL / gdshader 着色器**以及 **Git + Git LFS 二进制资产版本控制**。

原版工作流（前置拷问 → 领域词典 → 规格切片 → 紧反馈实现 → 双轴审查）的骨架与节奏感非常舒服，但原版默认围绕 Web 前后端（JS/TS、React 路由、REST API、Jest Mock、SQL）编写。本 `dev` 分支保留了那套让人上瘾的可控工程节奏，同时把底层假设、代码范例、原型形态、验证接缝和审查坏味道彻底重铸为**游戏制作与技术美术的日常语言**。

## 30 秒安装与启用

本地链接模式、插件包模式与外部技能管理器（如 Magpie Library）**三选一**即可（混装会导致技能重复出现或语义覆盖）。

> **重要提醒**：`scripts/link-skills.ps1` 与 `scripts/link-skills.sh` 仅为本仓库维护者自用的 `dev-only` 链接脚本，并非面向普通用户的官方安装器。如果本机已使用 Magpie Library 等外部技能管理器托管上游 `mattpocock/skills` 或其他同名技能，请勿直接运行本地链接脚本覆盖同名目录，避免产生语义分裂。

### 推荐：本地克隆 `dev` 分支并软链接（维护者自用，随改随生效）

```bash
git clone -b dev https://github.com/ioOvOoi/skills.git ~/ta-skills
```

- **Windows (PowerShell，免管理员权限创建目录联接)**:

```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\ta-skills\scripts\link-skills.ps1"
```

默认链接到 `~/.claude/skills` 与 `~/.agents/skills`。如需额外链接到 Antigravity 或 Pi，可显式传入 `-IncludeAgy` 或 `-IncludePi`。目标目录已存在且为真实目录，或是指向仓库外部的联接时，脚本默认打印警告并跳过，仅在显式传入 `-Force` 时才会先备份原目录（`.bak-<时间戳>`）再重建联接。

- **macOS / Linux / Git Bash**:

```bash
bash ~/ta-skills/scripts/link-skills.sh
```

### 其他 Agent 安装方式

<details>
<summary><strong>Cursor / Codex / Windsurf / OpenCode (skills.sh)</strong></summary>

```bash
npx skills@latest add https://github.com/ioOvOoi/skills/tree/dev -a <agent>
```

勾选技能时请包含 `setup-ta-skills`。

</details>

<details>
<summary><strong>Gemini CLI</strong></summary>

`gemini skills install` 默认拉取仓库默认分支 `main`。在 `dev` 分支合入 `main` 前，请勿直接对远端 URL 执行该命令，否则安装到的是未包含 TA 改造的原版技能。合入 `main` 后可运行：

```bash
gemini skills install https://github.com/ioOvOoi/skills.git --path skills/engineering
gemini skills install https://github.com/ioOvOoi/skills.git --path skills/productivity
```

合入前如需试用 `dev` 分支，请先克隆本地 `dev` 分支再从本地目录安装：

```bash
git clone -b dev https://github.com/ioOvOoi/skills.git ~/ta-skills
gemini skills install ~/ta-skills/skills/engineering
gemini skills install ~/ta-skills/skills/productivity
```

</details>

### 在游戏工程中运行一次 `/setup-ta-skills`

进入你的 UE5 或 Godot 工程根目录后运行一次 `/setup-ta-skills`，它会自动探测并写入：

- **引擎与管线栈 (`docs/agents/ta-stack.md`)**：识别 `.uproject` / `project.godot` / DCC 脚本目录、无头命令行路径、**二进制资产安全红线**（严禁文本篡改 `.uasset`/`.umap`，保护 Godot `uid://` 与 `ext_resource` 映射）以及目标平台帧预算。
- **任务追踪器 (`docs/agents/issue-tracker.md`)**：支持单人/小团队极简本地 `.scratch/` Markdown 追踪，也支持 GitHub / GitLab / Jira。
- **领域术语表规范 (`docs/agents/domain.md`)**：统一项目黑话与管线 ADR 决策存储位置。

## 为什么这套技能能治好 AI 做游戏 TA 的四大通病

### 1. “写出来的 Shader / 工具根本不是我要的美术手感”

直接让 AI 写消融材质、地形混合或资产批处理工具，它往往上来就糊一堆数学节点或死板脚本：没问你是 Forward+ 还是延迟渲染、没问移动端 `half` 精度、没问美术师希望调几个滑条，也没问极端逆光和远景 Mipmap 怎么表现。

**解法**：每次动手前先跑 [`/grill-with-docs`](./skills/engineering/grill-with-docs/SKILL.md)（无工程目录时跑 [`/grill-me`](./skills/productivity/grill-me/SKILL.md)）。Agent 会按设计树前沿一轮轮向你发问并给出推荐选项，把渲染路径、性能预算、暴露给美术师的参数语义和 DCC 导出边界全部钉死再动手。

### 2. “项目黑话鸡同鸭讲，母材质、实例、烘焙、代理全混在一起”

游戏团队里一个词往往背着三层意思：“材质”到底指母材质 `M_Master`、材质实例 `MI_` 还是物理表面类型？“烘焙”是指 Lightmap、Houdini VAT 顶点动画纹理，还是 Substance 高模烘低模？

**解法**：[`/grill-with-docs`](./skills/engineering/grill-with-docs/SKILL.md) 在对话中会自动驱动 [`/domain-modeling`](./skills/engineering/domain-modeling/SKILL.md)，把统一命名沉淀进根目录 `GLOSSARY.md`，并把高逆转成本的管线取舍（例如“角色染色采用 Custom Primitive Data 而非动态材质实例 MID”、“ORM 通道打包约定”）记入精简的 `docs/adr/`。后续每个会话天然说同一种项目黑话，省 Token 且命名高度一致。

### 3. “AI 瞎碰二进制资产、视觉效果硬写假单元测试、遇到渲染闪烁只会瞎猜”

Web 工作流喜欢万物皆写单元测试，但你不可能用 `expect()` 断言一个水面高光“好不好看”；反过来，遇到 GPU NaN 泛光爆炸、大世界坐标抖动或 Cook 崩溃时，没有复现闭环只靠读代码猜原因就是灾难。

**解法**：
- [`/shader-lookdev`](./skills/engineering/shader-lookdev/SKILL.md) 提供 UE5 (HLSL / `.ush` / Material Graph) 与 Godot 4 (`.gdshader` / `.gdshaderinc`) 的空间变换、精度、静态开关变体控制与通道打包纪律。
- [`/asset-validation`](./skills/engineering/asset-validation/SKILL.md) 与 [`/tdd`](./skills/engineering/tdd/SKILL.md) 将**可自动化的管线/几何数据/资产门禁**（走无头命令行先红后绿）与**视觉 Lookdev**（走标准校准测试场 Lookdev Gym + 客观指令数/采样数/毫秒预算验收）清晰分层。
- [`/diagnosing-bugs`](./skills/engineering/diagnosing-bugs/SKILL.md) 强制先建立秒级变红的反馈闭环（固定机位测试关卡直启、Headless 单资产复现、RenderDoc / Unreal Insights / Godot Profiler 基线或假彩色调试输出），未复现最小化前严禁乱改代码。

### 4. “母材质连成 80 个开关的盘丝洞，批处理逻辑全绑死在编辑器按钮回调里”

AI 写工具极易产出“浅模块”：要么造出一个暴露几十个底层数学乘数、变体爆炸的超级母材质，要么把 300 行资产处理代码直接塞进 `EditorUtilityWidget` 或 Godot `EditorPlugin` 的按钮点击回调里，既没法命令行跑批处理，也没法做自动化测试。

**解法**：[`/codebase-design`](./skills/engineering/codebase-design/SKILL.md) 贯彻**深模块（Deep Module）**设计（窄美术参数接口 + 深内部实现；纯无头核心管线模块 + 极薄编辑器 UI 适配器），配合 [`/improve-codebase-architecture`](./skills/engineering/improve-codebase-architecture/SKILL.md) 定期生成可视化 HTML 架构体检报告，及时收拢泄漏的接缝。

## 技能总览 (Reference)

所有技能按触发权限分为两类：**用户主动调用（User-invoked）**仅在你输入 `/技能名` 时运行，负责编排主流程，平时零上下文开销；**模型可自动调用（Model-invoked）**既可手动输入，也可由 Agent 在匹配任务时自动加载。

### Engineering（技术美术工程核心）

**User-invoked（用户主动调用）**

- **[ask-ta](./skills/engineering/ask-ta/SKILL.md)**: 记不清该用哪个技能或怎么衔接上下文时直接问它，TA 全流程导航路由。
- **[setup-ta-skills](./skills/engineering/setup-ta-skills/SKILL.md)**: 初始化当前游戏/工具仓库的引擎栈（UE5 / Godot 4 / DCC）、二进制资产安全边界、任务追踪器、分诊标签与领域文档结构。每个仓库首次运行一次。
- **[grill-with-docs](./skills/engineering/grill-with-docs/SKILL.md)**: 面向技术美术方案的深度拷问，对齐渲染路径、帧预算、美术参数与管线边界，同时实时更新 `GLOSSARY.md` 与 `docs/adr/`。
- **[wayfinder](./skills/engineering/wayfinder/SKILL.md)**: 规划超出单次会话容量的大型技术美术开荒工程（如新渲染管线、PCG 大世界植被体系），在追踪器上建立共享决策地图并逐个击破迷雾。
- **[to-spec](./skills/engineering/to-spec/SKILL.md)**: 不再重复提问，直接把已讨论清楚的方案合成为技术美术规格书（含引擎渲染约束、性能与变体预算、美术 UX 与验收接缝）并发布到追踪器。
- **[to-tickets](./skills/engineering/to-tickets/SKILL.md)**: 将规格书或计划拆解为端到端的“曳光弹（Tracer Bullet）”垂直切片任务单（打通 DCC/源数据 → 管线/Shader → 引擎 Gym 验收）及阻塞依赖边。
- **[implement](./skills/engineering/implement/SKILL.md)**: 按规格书或单张任务单执行开发，遵守二进制资产保护红线，在约定接缝驱动 `/tdd`、`/asset-validation` 与 `/shader-lookdev`，提交后自动跑 `/code-review`。
- **[implement-spec](./skills/engineering/implement-spec/SKILL.md)**: 在一条集成分支上并发推进整份规格书的任务图（自动规避二进制 `.uasset` 与共享 `.tscn` 并发写冲突），收尾统一执行 `/code-review`。
- **[improve-codebase-architecture](./skills/engineering/improve-codebase-architecture/SKILL.md)**: 扫描 Shader 库、母材质分层、DCC 脚本与编辑器插件中的浅模块和耦合泄漏，生成可视化 HTML 诊断报告并针对选定项拷问深化。
- **[triage](./skills/engineering/triage/SKILL.md)**: 驱动美术报障、渲染问题与工具需求的分诊状态机（查重、核对 `.out-of-scope/`、复现验证、生成 Agent Brief）。
- **[retro](./skills/engineering/retro/SKILL.md)**: 会话后环境复盘，把踩过的坑沉淀为自动化资产校验规则、Shader 编译检查、编码规范或导航指针。

**Model-invoked（模型自动 / 手动皆可调用）**

- **[shader-lookdev](./skills/engineering/shader-lookdev/SKILL.md)**: UE5 (HLSL / `.ush` / Material Graph) 与 Godot 4 (`.gdshader` / `.gdshaderinc`) 着色器与材质开发纪律：坐标空间、半精度与大世界坐标 LWC、变体控制、顶点前移、ORM 通道打包与 GPU 复杂度核验。
- **[dcc-comfy-pipeline](./skills/engineering/dcc-comfy-pipeline/SKILL.md)**: Houdini (`hython` / VEX / HDA / VAT)、Blender (`blender -b` / `bpy.data` 免上下文崩溃批处理)、ComfyUI（`.api.json` 无头驱动、去光影 Albedo / 无缝平铺 / 法线 Y+与Y-手性转换）至双引擎的管线纪律与 Git LFS 防爆仓规范。
- **[visual-code-comments](./skills/engineering/visual-code-comments/SKILL.md)**: 节点图思维的可视化代码注释纪律：在复杂 Shader、Houdini VEX 与跨工具管线代码顶部嵌入中英文永不错位的“左脊柱信号流程图 + 坐标空间/通道标注 + 正文阶段路标”，并支持对难懂的现成 AI 代码一键无损加装流程图注释。
- **[visual-feedback](./skills/engineering/visual-feedback/SKILL.md)**: 多模态视觉反馈与 MCP 实时编辑器验证闭环：打通 UE 5.8+ Unreal MCP、Godot MCP、Blender MCP 与无头离屏 2x2 四宫格诊断图（Lit + Unlit Albedo + Normal + Roughness/Wireframe），让 Agent 改完自己看图验效，终结“运行时眼盲”。
- **[asset-validation](./skills/engineering/asset-validation/SKILL.md)**: 构建与运行涵盖 UE5、Godot 4、Houdini/Blender 导出前拦截、ComfyUI PBR 贴图质检及 Git LFS 预提交检查的全链路自动化资产门禁。
- **[prototype](./skills/engineering/prototype/SKILL.md)**: 编写抛弃式快速验证原型：支持 **Lookdev 视觉分支**（在隔离测试关卡同屏切换 3 套差异化 Shader/材质/VFX 方案并对比 GPU 耗时）与 **管线逻辑分支**（剥离 Editor UI 的纯数据变换脚本或单文件 HTML 可视化预览器）。
- **[diagnosing-bugs](./skills/engineering/diagnosing-bugs/SKILL.md)**: 渲染伪影、GPU/CPU 掉帧、导入/Cook 崩溃的六阶段诊断闭环：建立秒级变红反馈环 → 裁剪至最小复现场景/资产 → 可证伪假设 → 带标记插桩/假彩色输出/耗时二分 → 修复与防回归校验 → 清理调试痕迹。
- **[tdd](./skills/engineering/tdd/SKILL.md)**: 技术美术与管线工具的红绿测试闭环：在约定接缝处对管线脚本、数据转换和校验器做垂直切片测试，同时避免对主观视觉效果硬写自欺欺人的假测试。
- **[codebase-design](./skills/engineering/codebase-design/SKILL.md)**: 设计深模块（Deep Module）的统一架构语言：窄接口深实现、无头管线核心与编辑器 UI 解耦、DCC 至引擎接缝设计，以及 Design-It-Twice 多方案并行推演。
- **[domain-modeling](./skills/engineering/domain-modeling/SKILL.md)**: 主动打磨游戏与 TA 领域模型：挑战含糊术语、用极端生产场景做压力测试、实时维护 `GLOSSARY.md` 与 `docs/adr/`。
- **[code-review](./skills/engineering/code-review/SKILL.md)**: 基于基准提交的双轴并行子智能体审查：**Standards 轴**（项目规范 + TA 坏味道基线：变体爆炸、逐像素浪费、暴露底层管线、Tick 轮询、UI 耦合批处理、硬编码资产路径）与 **Spec 轴**（规格完整度与性能预算核对）。
- **[pr](./skills/engineering/pr/SKILL.md)**: 技术美术 PR / MR 描述模板：最小直观结构图 + 视口截图/RenderDoc/Profiler 前后对比硬证据 + 单向门/双向门风险（二进制重存、Redirector、UID 爆炸半径）评估。
- **[research](./skills/engineering/research/SKILL.md)**: 派发后台子智能体针对一手权威资料（Epic/Godot 引擎源码与官方文档、图形 API 规范、SIGGRAPH/GDC 资料、DCC 官方 API）做深度调研，并在仓库内沉淀带引用的 Markdown 报告。
- **[wizard](./skills/engineering/wizard/SKILL.md)**: 生成交互式终端向导脚本，一步步引导人工完成 Agent 无法代劳的配置（绑定引擎命令行路径、配置 Perforce/LFS 凭证、填写构建机密钥或必须进编辑器 GUI 点击的初始化步骤）。

### Productivity（通用设计与协作效率）

**User-invoked（用户主动调用）**

- **[grill-me](./skills/productivity/grill-me/SKILL.md)**: 无仓库状态下的纯粹设计树拷问（适合前期构思美术风格方案、管线蓝图或技术分享提纲）。
- **[handoff](./skills/productivity/handoff/SKILL.md)**: 将当前会话压缩为便携交接文档（适合在 DCC 工具仓库、UE/Godot 工程目录、独立原型目录或不同 AI 工具之间无缝接力）。
- **[teach](./skills/productivity/teach/SKILL.md)**: 将当前目录作为跨会话的状态化私教空间，系统攻克图形学数学、PBR 光学、HLSL/GLSL、UE5 RDG/PCG、Godot RenderingDevice 或 Houdini VEX，产出可打印的精美 HTML 交互讲义与速查表。
- **[to-questionnaire](./skills/productivity/to-questionnaire/SKILL.md)**: 当关键决策卡在主美、渲染主程或策划脑子里时，针对信息缺口生成一份对方异步填写毫无负担的 Markdown 决策问卷。
- **[wait-what](./skills/productivity/wait-what/SKILL.md)**: 一旦某条回复没看懂，随时输入它喊停；Agent 会结合你的 `GLOSSARY.md` 词汇用直白清晰的技术大白话重新解释。

**Model-invoked（模型自动 / 手动皆可调用）**

- **[grilling](./skills/productivity/grilling/SKILL.md)**: 支撑 `grill-me`、`grill-with-docs`、`triage`、`wayfinder` 与 `improve-codebase-architecture` 的底层设计树分轮拷问原语。
- **[writing-for-agents](./skills/productivity/writing-for-agents/SKILL.md)**: 编写高质量 Agent 文档（`SKILL.md`、`AGENTS.md` / `CLAUDE.md` 与上下文指针）的设计方法论。

## 致谢与上游来源（Credits & License）

本仓库（`ioOvOoi/skills`，`dev` 分支）基于原作者 **Matt Pocock** 开源的 [`mattpocock/skills`](https://github.com/mattpocock/skills)（基线版本 `1.3.2`，提交 `6634aff`）改造扩展，沿用上游 **MIT 许可**（详见 [LICENSE](./LICENSE)）。

- **保留的核心工作流骨架**：延续上游的拷问定界（`grilling` / `grill-me` / `grill-with-docs`）、领域建模（`domain-modeling`）、规格与切片（`to-spec` / `to-tickets`）、紧反馈执行与并发集成（`implement` / `implement-spec`）、双轴审查（`code-review`）、故障诊断（`diagnosing-bugs`）、分诊状态机（`triage`）、大型规划（`wayfinder`）、深模块设计（`codebase-design` / `improve-codebase-architecture`）、调研（`research`）、复盘（`retro`）及协作效率工具（`handoff` / `teach` / `to-questionnaire` / `wait-what` / `writing-for-agents`）。
- **重命名与适配**：将原路由器 `ask-matt` 与仓库初始化技能 `setup-matt-pocock-skills` 重铸为面向技术美术的 `ask-ta` 与 `setup-ta-skills`，并将原型（`prototype`）、测试驱动（`tdd`）、双轴审查（`code-review`）、PR 模板（`pr`）等技能的范例与检查清单改写为 UE5 / Godot 4 / DCC / Git LFS 语境。
- **新增 TA 专属技能**：新增 `shader-lookdev`、`asset-validation`、`dcc-comfy-pipeline`、`visual-feedback` 与 `visual-code-comments` 五项核心技能，补齐着色器开发、全链路资产门禁、Houdini/Blender/ComfyUI 跨软件管线、MCP 实时与多模态四宫格视觉自检以及节点图式代码流程图注释。
