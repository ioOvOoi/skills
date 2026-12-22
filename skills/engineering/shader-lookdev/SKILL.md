---
name: shader-lookdev
description: "UE5 (HLSL, .ush/.usf, Material Graph) 与 Godot 4 (.gdshader, .gdshaderinc, Compositor[Godot 4.3+ CompositorEffect 主要运行 GLSL Compute Shader / RenderingDevice，而非 .gdshader]) 着色器开发、母材质接口设计与 GPU 性能优化纪律。当用户编写、修改、审查或优化 Shader、材质节点架构、后处理、程序化纹理或视觉特效材质时自动启用。"
---

# Shader & Lookdev (着色器与材质开发纪律)

技术美术写 Shader 不是在 Shadertoy 里炫技堆公式，而是在**严格的目标帧预算下，交付一套美术师调起来顺手、极端光照下不穿帮、且不会拖垮包体与变体编译的生产级材质模块**。

在动手编写或改动任何材质/Shader 前，先阅读项目的 `GLOSSARY.md`、`docs/adr/` 与 `docs/agents/ta-stack.md`（若存在），遵守项目既定的渲染路径与贴图打包约定，并参考 [UE-GODOT-CHEATSHEET.md](UE-GODOT-CHEATSHEET.md) 核对跨引擎坐标空间与 API 细节。

## 核心五大纪律

### 1. 美术师优先的窄接口（Artist-First Interface）

按照 `codebase-design` 的深模块原则，**母材质 / Shader 的 `uniform` 参数列表就是它暴露给美术团队的公共接口**：

- **暴露艺术语义，隐藏底层数学**：美术师需要的是 `EdgeWearContrast`（边缘磨损对比度，范围 `0.0 ~ 1.0`）、`WaterMurkinessDepth`（水体浑浊深度，单位米/厘米），而不是 `PowExponent_B = 4.37` 和 `SubtrahendOffset = -0.18`。
- **一切参数带分组、默认值与物理合理边界**：
  - Godot `.gdshader`：使用 `group_uniforms` 清晰分组，颜色必加 `: source_color`，数值必加 `: hint_range(min, max, step)`，纹理必加明确过滤/重复与默认回退提示（如 `: hint_default_white` / `: hint_normal` / `: filter_linear_mipmap`）。
  - UE5 Material / Python 生成脚本：设置清晰的 `Group`、`SortPriority`、`SliderMin`/`SliderMax`，默认值必须保证**新建空白 Material Instance 赋给白模时视觉上立刻合理可用**（绝不出现全黑、全紫或 NaN 泛光爆炸）。
- **逐实例变化走实例数据通道**：角色受击闪白、植被个体色相偏移、建筑破损度等逐物体高频变化，在 UE5 优先走 **Custom Primitive Data / PerInstanceCustomData**，在 Godot 4 优先走 **`instance uniform`**，绝不诱导下游每帧克隆材质或海量生成动态材质实例（MID）破坏合批。

### 2. 变体（Permutations）与静态开关门禁

- 每增加一个布尔静态开关（UE `StaticSwitchParameter` / 预处理器宏组合），都要质问自己：**关掉它到底省下了多少真实带宽或采样器？**
- **硬规则**：仅省几条 ALU 算术指令（如颜色叠加、UV 偏移、简单遮罩乘算）禁止新增静态开关，改用默认值为 `0` 或 `1` 的连续标量参数。只有整块高开销特性（如多步视差遮蔽 POM、三平面投影 Triplanar 的 3 倍采样、次表面散射双层采样、复杂风场顶点解算）才允许设立静态开关，或直接拆分为职责单一的兄弟专用材质（如 `M_Env_Opaque` 与 `M_Env_Triplanar` 分离，往往比一个 64 开关的万能 Uber-Shader 更好维护且更少变体冗余）。

### 3. 逐像素吝啬原则（Vertex Hoisting & Bandwidth First）

现代游戏渲染绝大多数时候卡在**带宽（Texture Fetch / Register Pressure / Overdraw）**而非简单算术，但片元阶段的无脑堆叠仍会压垮移动端与高分辨率帧率：

- **能放预计算就不放运行时，能放顶点阶段（Vertex / Custom UV / `varying`）就不放片元阶段（Fragment / Pixel）**：与像素位置无关的物体级矩阵变换、相机距离衰减因子、全局风场基础相位、朝向遮罩，一律前移到顶点着色器计算并通过插值器传入片元。
- **贴图采样预算与通道打包**：严格复用通道（如 `ORM` 打包），核查每一张非色彩贴图关闭 `sRGB`。能用一张低分辨率 Lut / 顶点色（Vertex Color RGBA）+ 世界噪声破除重复感（Macro Tiling Breakup）解决的，绝不堆叠四五层 4K 贴图混合。
- **半透明与 Alpha Clip（Masked）克制**：Masked（`discard` / `ALPHA_SCISSOR_THRESHOLD`）在移动端 Tile-Based GPU（TBDR）与 UE Nanite 上会打断 Early-Z 优化并放大 Overdraw。植被叶片优先收紧网格轮廓减少空白透明像素，不透明部分与透贴部分分离材质槽。

### 4. 精度与数值安全（防 NaN / Inf / 大世界抖动）

一个像素算出 `NaN` 或 `Inf`，经过引擎 Temporal AA / TSR 与 Bloom 降采样扩散后，就会变成满屏闪烁的黑块或刺眼白光：

- `pow(x, y)` 底数必须先截断：`pow(max(x, 1e-5), y)`（负底数或 `pow(0, 0)` 在不同图形后端未定义）。
- `normalize(v)` 当输入向量可能为零（如零强度切线偏移、重合点差值）时必须加安全保护：`v / max(length(v), 1e-5)` 或先判长。
- `acos()` / `asin()` 输入必须 `clamp(x, -1.0, 1.0)`（浮点误差算出 `1.00001` 会直接吐出 `NaN`）。
- 除法分母必须有下界保护 `max(denom, 1e-5)`。
- 核查大世界坐标（远离原点 10km+ 时的 UV 与噪声精度）以及移动端 `half`（上限 `65504`，精度约 3 位有效十进制）溢出问题：时间累加量 `TIME` 传入三角函数前先做周期折叠（GLSL/Godot 4 用 `mod(TIME, ...)` / `fract()`，HLSL/UE5 用 `fmod(Time, ...)` / `frac()`）！

### 5. 标准校准场（Lookdev Gym）与性能量化交付

给出 Shader 代码或节点装配方案时，必须同步给出**如何验收它没有翻车**：

1. **多光照校准检查**：不仅要在正午阳光下看，必须验证**纯漫反射阴天（无直射光看 Albedo 能量是否过曝/死黑）**、**强逆光掠射角（看 Fresnel 与粗糙度边缘是否漏光）**以及**运动镜头下 TAA/TSR 是否产生拖影鬼影（需不需要输出正确的 Previous Frame World Position Offset / Motion Vectors）**。
2. **量化开销指标**：交代预期的贴图采样器数量（Texture Samplers）、主要开销所在阶段（Vertex vs BasePass Pixel vs ShadowDepthPass），以及在 UE（Material Stats / `Alt + 8` Shader Complexity 视图（或控制台 `viewmode shadercomplexity`） / `stat gpu`）或 Godot（Visual Profiler 帧阶段耗时）中的核对方法。

### 6. 实时编译与多模态视觉自检联动

完成 `.gdshader`、`.ush` 或材质生成脚本后，主动调用 Skill 工具加载 "visual-feedback"：若已连接引擎 MCP 或具备无头抓图条件，先验证零编译报错，再通过 **2x2 四宫格诊断图（Lit 掠射光 + Unlit Albedo + Normal + Roughness）** 亲自确认无黑块、无绿通道法线反相、无误开 sRGB 油腻感后再交付。

### 7. 内嵌信号与空间流程图注释

编写超过一个阶段的 `.gdshader`、`.gdshaderinc` 或 `.ush`/`.hlsl` 文件时，调用 Skill 工具加载 "visual-code-comments"：在文件或核心函数顶部附上**左脊柱开放式信号流图**，明确标出 `Vertex -> Fragment -> Light` 跨阶段插值量、坐标空间转换（如 `View -> World`）以及贴图 `RGBA` 通道拆包约定，让人类一眼看穿连线拓扑。
