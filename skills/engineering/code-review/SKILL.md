---
name: code-review
description: "对自指定基准点（Commit、分支、Tag 或 merge-base）以来的全部改动执行双轴并行审查：Standards 轴（遵守项目规范 + 技术美术 Shader/引擎坏味道基线）与 Spec 轴（完整还原需求规格与 GPU/资产性能预算）。当用户要求审查分支、PR、未提交改动或说“review since X”时启用。"
---

# Two-Axis TA Code & Shader Review (技术美术双轴并行审查)

将自基准点以来的代码、Shader 与管线脚本改动拆成**两条互不干扰的独立维度**，派发**两个并行子智能体**（均以全新上下文窗口启动）同时审查，最后汇总并列输出：

- **Standards（规范与 TA 坏味道轴）**：改动是否符合仓库记录的编码/材质规范、资产红线以及技术美术通用坏味道基线？
- **Spec（规格与性能预算轴）**：改动是否完整、准确地实现了原始任务单/规格书的要求与性能预算，有无漏项或擅自镀金？

若仓库尚未配置任务追踪器，提示用户先运行 `/setup-ta-skills`。

## 执行流程

### 1. 锁定基准点与变更集

以用户指定的引用为基准点（如 `main`、`dev`、`HEAD~3`、特定 SHA）；未指定时先询问用户。
运行 `git rev-parse <fixed-point>` 验证有效后，通过 `git diff --merge-base <fixed-point>`、未跟踪新增文件 `git ls-files --others --exclude-standard` 以及提交列表 `git log <fixed-point>..HEAD --oneline` 锁定审查范围（还要检查是否误混入了本不该变动的二进制大文件或临时缓存目录如 `.godot/`、`Intermediate/`、`Saved/`）。

### 2. 定位原始规格书 (Spec Source)

按优先级查找：(1) 提交信息关联的任务单号；(2) 用户传入的规格书路径；(3) `.scratch/`、`docs/` 或 `specs/` 下匹配当前分支/特性的 `spec.md` 或任务单；(4) 均未找到则询问用户（若确认本次无规格书，则跳过 Spec 子智能体并在报告中注明）。

### 3. 收集项目规范源 + 技术美术坏味道基线

检索仓库内的 `CODING_STANDARDS.md`、`CONTRIBUTING.md`、`docs/agents/ta-stack.md`、`GLOSSARY.md` 与相关 `docs/adr/`。

除仓库显式规范外（**仓库显式规范永远拥有最高优先级**），Standards 子智能体始终携带以下**技术美术与引擎坏味道基线**（基线项均作为“需人工裁量的高风险提示”，而非死板报错）：

**A. Shader 与材质架构坏味道**
- **Permutation Explosion（变体爆炸隐患）**：为省几条简单算术指令新增了 `StaticSwitch` 或宏组合，可能拖垮 PSO 编译与打包耗时。-> 改用连续标量参数或拆分为独立专用材质。
- **Per-Pixel Waste（逐像素冗余计算）**：把与像素无关的常量矩阵变换、相机距离因子或低频相位塞在 `fragment()` / Pixel Shader 里每像素重算，或在动态分支内做无导数保护的贴图采样。-> 前移至顶点阶段插值，或改用 `textureLod` / `SampleGrad`。
- **Numerical Fragility（数值与精度脆弱点）**：未保护的 `pow(负/零)`、`normalize(零向量)`、`acos(越界)`、除零风险、大世界坐标（LWC）直接转 `half`、或非色彩贴图未声明线性/非 sRGB 提示。-> 补齐数值下界截断与空间转换。
- **Exposed Plumbing（底层管线外露）**：把无美术语义的魔法乘数、偏移量裸露为公共 `uniform` 参数，或缺少分组与 `hint_range` / `SliderMin-Max` 边界。-> 收敛为带合理默认值的美术语义参数。

**B. 引擎运行时与工具管线坏味道**
- **Frame-Tick Polling（每帧轮询滥用）**：在 `Tick` / `_process` 中每帧遍历节点、字符串查找参数或每帧新建动态材质实例（MID），本可用事件信号、定时器或 Custom Primitive Data / `instance uniform` 解决。
- **UI-Trapped Pipeline Logic（批处理绑死界面）**：把资产扫描、校验或导出逻辑直接写死在 `EditorUtilityWidget` / `EditorPlugin` 按钮回调里，无法命令行无头测试与批处理。-> 抽离无头纯数据内核。
- **Hardcoded Asset Paths & UID Hazard（硬编码路径与二进制/UID 破坏风险）**：在代码里散落硬编码 `/Game/...` 或 `res://...` 魔法字符串（重命名即断链），手改破坏 Godot `.tscn`/`.tres` 的 `uid://` 与 `ext_resource` 索引，或企图直接文本篡改二进制文件。
- **Unbounded Resource Growth（无界显存/Draw Call 增长）**：未池化的高频粒子/贴花生成、加载全工程资产进内存却不走 AssetRegistry 元数据过滤、未释放临时 RenderTarget。

**C. DCC (Houdini / Blender)、ComfyUI 与 Git LFS 管线坏味道**
- **`bpy.ops` Headless Fragility（Blender 上下文脆弱调用）**：在批处理或工具核心中滥用依赖活动视口上下文的 `bpy.ops.*`（在 `blender -b` 下极易因 `poll()` 失败崩溃），或 Blender Python 脚本异常退出未显式 `sys.exit(1)`。-> 改用 `bpy.data` / `bmesh` / `depsgraph`。
- **Houdini Python Per-Point Loop（Houdini 逐点 Python 慢循环）**：用 Python `for pt in geo.points()` 遍历大规模几何体读写属性。-> 下沉为 VEX `Attribute Wrangle` 或原生 SOP。
- **ComfyUI UI-JSON Misuse & Un-delit Albedo（ComfyUI 格式混用与脏 PBR 贴图）**：向 `/prompt` 传了画布 UI JSON、靠硬编码数字键名改节点而不认语义标题、未锁定 `seed`、未脱除烘焙光影就直接当 BaseColor，或未区分 UE5(Y-) 与 Godot(Y+) 法线绿通道方向。
- **Git LFS Bypass & Model Weight Leak（LFS 漏配与大模型权重泄漏）**：新增二进制资产后缀未配 `.gitattributes` `filter=lfs`，在并行任务中无锁争抢 `lockable` 二进制文件，或误将 `.safetensors`/`.ckpt`/`*.blend1`/`Saved/`/`.godot/` 纳入版本控制。

**D. 可读性与流程图注释坏味道 (`visual-code-comments`)**
- **Opaque Wall of Math / Pipeline（天书式无图长代码）**：超过 3 个阶段的复杂 Shader、VEX 或跨软件批处理函数既无顶部信号/空间流程图，也无阶段路标，人类难以一眼看清坐标空间与通道流向。
- **Stale Flow Comment（过期流程图撒谎）**：修改了函数分支、通道分配或坐标空间，却忘了同步更新顶部的内嵌流程图注释（**高危违规**，必抓！）。
- **Parrot Comments & Misaligned Boxes（复读机废话注释与封闭歪框）**：满篇 `x += 1 // x加1` 或使用了中英文混排必歪的四面封闭字符方框。

**E. 通用代码结构坏味道**
- **Mysterious Name（命名偏离 `GLOSSARY.md` 或含义不明）**、**Duplicated Logic（Shader Include 或管线脚本重复抄写同一公式）**、**Shotgun Surgery（改一个通道约定要散改十几个文件）**、**Data Clumps（同一组上下文参数到处结伴传参）**、**Speculative Generality（为规格书没提的假想需求提前过度抽象）**。

### 4. 并发派发双子智能体并原样汇总

同时启动 **Standards 子智能体**（传入 diff、项目规范文件清单及完整 TA 坏味道基线全文，要求区分“违反项目硬规范”与“基线坏味道提示”，定位到具体文件与代码段）与 **Spec 子智能体**（传入 diff 与规格书全文，逐条核查：(a) 漏做或只做了一半的需求与性能预算；(b) 规格书没要的越界镀金；(c) 表面写了但计算公式/坐标空间/边界条件明显写反的错误实现）。

最后在 `## Standards` 与 `## Spec` 两个一级标题下**分开独立呈现**两份报告（绝不把两边混合重排，因为“代码很规范但做错了效果”和“效果对了但把母材质变体搞炸了”是两类性质完全不同的风险），末尾用一行总结两轴各自发现的问题数与各自最严重的一项。
