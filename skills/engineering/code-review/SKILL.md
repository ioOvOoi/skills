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

在继续之前，必须先确认 `<fixed-point>` 解析成功，且 `git diff --merge-base <fixed-point>` 与未跟踪新增文件列表至少有一项非空。引用无效或 diff 为空时立即在此失败并提示用户，绝不把空变更集派发给两个并行子智能体。

### 2. 定位原始规格书 (Spec Source)

按优先级查找：(1) 提交信息关联的任务单号；(2) 用户传入的规格书路径；(3) `.scratch/`、`docs/` 或 `specs/` 下匹配当前分支/特性的 `spec.md` 或任务单；(4) 均未找到则询问用户（若确认本次无规格书，则跳过 Spec 子智能体并在报告中注明）。

### 3. 收集项目规范源 + 技术美术坏味道基线

检索仓库内的 `CODING_STANDARDS.md`、`CONTRIBUTING.md`、`docs/agents/ta-stack.md`、`GLOSSARY.md` 与相关 `docs/adr/`。

除仓库显式规范外，Standards 子智能体始终携带以下**技术美术与引擎坏味道基线**（两条铁律：1. **仓库显式规范永远拥有最高优先级**，若仓库规范明确认可某种写法，则抑制对应基线坏味道；2. **基线项始终是需人工裁量的高风险发现**，如“疑似 Feature Envy”，绝非死板硬报错，且静态工具如 linter、类型检查或资产校验脚本已强制拦截的项直接跳过）：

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
- **`bpy.ops` Headless Fragility（Blender 上下文脆弱调用）**：在批处理或工具核心中滥用依赖活动视口上下文的 `bpy.ops.*`（在 `blender -b` 下极易因 `poll()` 失败崩溃），或 Blender 无头脚本漏传 `--python-exit-code 1` 且吞掉异常（仅靠 `sys.exit(1)` 仍可能返回 `0`）。-> 改用 `bpy.data` / `bmesh` / `depsgraph`，失败时直接抛出未捕获异常并配 `--python-exit-code 1`。
- **Houdini Python Per-Point Loop（Houdini 逐点 Python 慢循环）**：用 Python `for pt in geo.points()` 遍历大规模几何体读写属性。-> 下沉为 VEX `Attribute Wrangle` 或原生 SOP。
- **ComfyUI UI-JSON Misuse & Un-delit Albedo（ComfyUI 格式混用与脏 PBR 贴图）**：向 `/prompt` 传了画布 UI JSON、靠硬编码数字键名改节点而不认语义标题、未锁定 `seed`、未脱除烘焙光影就直接当 BaseColor，或未区分 UE5(Y-) 与 Godot(Y+) 法线绿通道方向。
- **Git LFS Bypass & Model Weight Leak（LFS 漏配与大模型权重泄漏）**：新增二进制资产后缀未配 `.gitattributes` `filter=lfs`，在并行任务中无锁争抢 `lockable` 二进制文件，或误将 `.safetensors`/`.ckpt`/`*.blend1`/`Saved/`/`.godot/` 纳入版本控制。

**D. 可读性与流程图注释坏味道 (`visual-code-comments`)**
- **Opaque Wall of Math / Pipeline（天书式无图长代码）**：超过 3 个阶段的复杂 Shader、VEX 或跨软件批处理函数既无顶部信号/空间流程图，也无阶段路标，人类难以一眼看清坐标空间与通道流向。
- **Stale Flow Comment（过期流程图撒谎）**：修改了函数分支、通道分配或坐标空间，却忘了同步更新顶部的内嵌流程图注释（高风险发现，需人工裁量；若仓库规范将其列为强制规则，则按违反硬规范处理）。
- **Parrot Comments & Misaligned Boxes（复读机废话注释与封闭歪框）**：满篇 `x += 1 // x加1` 或使用了中英文混排必歪的四面封闭字符方框。

**E. 通用代码结构坏味道（Fowler _Refactoring_ ch.3 基线）**
- **Mysterious Name（含义不明的命名）**：函数、变量或类型名不能揭示其用途或承载的数据，或偏离 `GLOSSARY.md`。-> 改名为诚实直白的名字；若起不出好名字，说明设计本身浑浊。
- **Duplicated Logic / Code（重复逻辑）**：本次改动的多处 hunk 或多个文件（含 Shader Include 与管线脚本）重复抄写同一逻辑或公式。-> 抽离共享形状，由各调用点共同复用。
- **Feature Envy（依恋情结）**：函数访问另一个对象或模块的数据远多于自身数据。-> 将该函数移到它所依恋的数据所属对象上。
- **Data Clumps（数据泥团）**：同一组字段或参数反复结伴传参。-> 打包成一个清晰的数据结构传递。
- **Primitive Obsession（基本类型偏执）**：用裸基础类型或魔法字符串代替本该有独立语义的领域概念（如裸字符串表示坐标空间或通道约定）。-> 为该概念定义小型专用类型或枚举。
- **Repeated Switches（重复分支判断）**：针对同一类型的 `switch` / `if` 级联在本次改动中多处重复出现。-> 改用多态分发，或收拢到共用映射表。
- **Shotgun Surgery（霰弹式修改）**：一个逻辑改动（如修改某通道约定）迫使 diff 散改十几个文件。-> 把总是同时变化的逻辑聚拢到单一模块。
- **Divergent Change（发散式变化）**：同一个文件或模块因为多个互不相关的原因被同时修改。-> 按变化原因拆分模块，使每个模块只因单一原因而改。
- **Speculative Generality（夸夸其谈的未来性）**：为规格书没提的假想需求提前添加抽象、参数或钩子。-> 删除多余抽象并内联回去，直到真实需求出现。
- **Message Chains（过长调用链）**：调用方依赖 `a.b().c().d()` 这类长链式导航。-> 在首个对象上提供一个高语义方法隐藏遍历细节。
- **Middle Man（中间人）**：类或函数大部分代码只是原样转发委托给其他对象。-> 删除多余中间层，直接调用真实目标。
- **Refused Bequest（被拒绝的遗赠）**：子类或实现者忽略或覆盖了父类绝大部分契约。-> 放弃继承，改用组合。

### 4. 并发派发双子智能体并原样汇总

同时启动两个拥有全新上下文窗口的前台并行子智能体，分别传入以下自包含 Prompt：

**Standards 子智能体 Prompt 模板**

```text
请审查自基准点 <fixed-point> 以来的改动是否符合仓库规范与坏味道基线。

变更范围：
- diff 命令：git diff --merge-base <fixed-point>
- 未跟踪文件：git ls-files --others --exclude-standard
- 提交列表：<粘贴 git log <fixed-point>..HEAD --oneline 输出>

仓库规范文件清单（请逐一读取）：
<列出检索到的 CODING_STANDARDS.md、CONTRIBUTING.md、docs/agents/ta-stack.md、GLOSSARY.md、相关 docs/adr/ 路径>

坏味道基线（全文贴入，子智能体无其他途径读取）：
<在此完整粘贴第 3 步的 A/B/C/D/E 全部坏味道基线及两条铁律>

审查要求：
按文件与 hunk 逐条报告：
(a) 违反仓库显式规范的位置：引用 `file + rule`（硬规范违规与建议需明确标注）；
(b) 命中的基线坏味道：写出坏味道名称并引用对应 hunk。
明确区分“违反仓库硬规范”与“基线坏味道人工裁量提示”；仓库显式规范优先级高于基线，若仓库规范认可某写法则抑制对应坏味道。跳过已被静态工具（linter、类型检查、资产校验脚本）覆盖的项。
```

**Spec 子智能体 Prompt 模板**

```text
请审查自基准点 <fixed-point> 以来的改动是否忠实实现原始规格书与性能预算。

变更范围：
- diff 命令：git diff --merge-base <fixed-point>
- 未跟踪文件：git ls-files --others --exclude-standard
- 提交列表：<粘贴 git log <fixed-point>..HEAD --oneline 输出>

规格书（路径或已拉取全文）：
<粘贴规格书全文或可读取路径>

审查要求：
逐条报告：
(a) 规格书要求但缺失或只做了一半的需求与性能预算；
(b) diff 中出现但规格书未要求的越界镀金（scope creep）；
(c) 看似已实现但计算公式、坐标空间或边界条件明显有误的实现。
每条发现必须原文引用对应的规格书行。
```

若第 2 步确认无可用规格书，跳过 Spec 子智能体并在最终报告 `## Spec` 下注明“无可用规格书（no spec available）”。

最后在 `## Standards` 与 `## Spec` 两个标题下**分开原样汇总**两份报告（绝不把两边混合重排，因为“代码很规范但做错了效果”和“效果对了但把母材质变体搞炸了”是两类性质完全不同的风险），末尾用一行总结两轴各自发现的问题数与各自轴内最严重的一项（不要跨轴挑唯一赢家）。
