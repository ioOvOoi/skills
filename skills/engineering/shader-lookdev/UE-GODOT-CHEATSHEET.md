# UE5 与 Godot 4 着色器跨引擎对照与陷阱速查

编写或审查跨引擎 / 特定引擎着色器代码时，对照本表核实坐标空间、精度修饰与管线差异，绝不凭直觉混用 API。

## 1. 坐标系与轴向约定

| 维度 | Unreal Engine 5 (HLSL / Material Graph) | Godot 4 (`.gdshader` / GLSL ES 3 / Vulkan) |
| --- | --- | --- |
| **世界坐标系手性与上方向** | 左手坐标系，**Z-Up**（+X 前，+Y 右，+Z 上） | 右手坐标系，**Y-Up**（-Z 前，+X 右，+Y 上） |
| **法线贴图绿通道 (G)** | 默认 DirectX 标准（**Y- / Green Down**） | 默认 OpenGL 标准（**Y+ / Green Up**） |
| **UV 原点** | 左上角 `(0, 0)` | 左上角 `(0, 0)`（3D 网格 UV）；注意 Viewport/Screen UV 采样方向核验 |
| **片元主空间** | Material Graph 节点多默认在 **Translated World Space** 或切线空间 | `spatial` 着色器 `fragment()` 内置 `VERTEX`、`NORMAL`、`VIEW` 默认在 **View Space（视图空间）**！ |

**高频翻车点**：
- 在 Godot 4 `fragment()` 中直接拿 `NORMAL.y` 当世界空间朝上遮罩（积雪/青苔）是**错的**！`NORMAL` 在 `fragment()` 里是视图空间，低头抬头积雪就会跟着镜头跑。正确做法：在 `vertex()` 中计算世界法线通过 `varying` 传过去，或在 `fragment()` 用 `(INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz`。
- 在 UE5 大世界（Large World Coordinates, LWC）中，直接对 `AbsoluteWorldPosition` 做大坐标 `sin()`、噪声哈希或转 `half` 会出现严重像素抖动（Swimming / Banding）。应优先使用 **Camera-Relative / Translated World Position**，或使用 Tile-Offset（Periodic World Position）后再降精度；在 UE 5.4+（含 5.5/5.7）自定义 HLSL 中处理大世界坐标推荐使用 `DoubleFloat.ush` 的 `FDF*` 类型与函数（如 `FDFVector3` / `DFDemote`），替代旧版 `FLWC*` 接口。

## 2. 变体（Permutations）与分支控制

- **Unreal Engine 5**:
  - 每个 `StaticSwitchParameter` 都会在材质树上引发组合式的 **PSO / Shader Permutation 翻倍**（N 个独立布尔静态开关最坏产生 $2^N$ 变体，拖垮打包 Cook 时间并诱发运行时 PSO 编译卡顿）。
  - **准则**：只有当某个分支包含**昂贵的额外贴图采样、多循环光线步进（Raymarching）或完整子着色模型**，且大批量材质实例确实永远不用它时，才配得上一个 `StaticSwitch`。仅省三四条算术指令（`lerp` / `saturate` / 颜色混合）一律用连续 `ScalarParameter`（置 `0` 自然失效）或 `DynamicBranch`（同一 Draw Call 内 uniform 一致时可走标量分支，但部分后端会展平评估双分支，需在生成后的 HLSL 中核验是否真跳转，必要时使用 Custom HLSL `[branch]`）。
  - 优先使用 **Custom Primitive Data (CPD)** 或 **PerInstanceCustomData** 传递逐物体差异（颜色、破损度、闪烁相位），避免在 Gameplay `Tick` 里为每个物体创建 `MID (MaterialInstanceDynamic)` 打断合批（Instancing / Nanite / Draw Call Merging）。
- **Godot 4**:
  - `.gdshader` 支持预处理器 `#ifdef` / `#if`（用于编写模块化 `.gdshaderinc` 或按画质档位拆分 Shader 文件）与 `uniform bool` 动态分支。
  - 逐实例差异优先使用 **`instance uniform`**（例如 `instance uniform vec4 hit_flash : source_color = vec4(0.0);`），可在保持 MultiMesh / 材质合批的前提下独立控制单物体表现，无需 `duplicate()` 复制一整份 `ShaderMaterial`！

## 3. 贴图打包与采样纪律

- **通道打包（Channel Packing）**：
  - 标准 PBR 灰阶贴图必须合并打包（如 `ORM`：`R = Ambient Occlusion`, `G = Roughness`, `B = Metallic`；若有独立 Mask 需求才使用 `A` 通道，因为 BC7 含 Alpha 体积是 BC1 的两倍，且移动端 ASTC/ETC2 需权衡块大小）。
  - **所有非颜色数据贴图（ORM、Mask、Flowmap、SDF、VAT、Height、Noise）必须关闭 `sRGB`（线性采样）！** 一旦误开 sRGB，Roughness 0.5 会被伽马曲线压到 ~0.21，材质瞬间假亮油腻。
- **法线贴图重构 Z**：
  - 双通道压缩法线（UE `TC_Normalmap` BC5 / Godot RG 法线压缩）只存 `X, Y`，必须在归一化前重构 `Z = sqrt(max(0.0, 1.0 - dot(xy, xy)))`。做切线空间法线混合时优先采用 **Reoriented Normal Mapping (RNM)** 或 **Whiteout Blend**，不要直接把两个法线向量粗暴相加归一（会冲淡细节深度）。
- **导数与 Mipmap 陷阱**：
  - 在非均匀动态条件分支（`if (mask > 0.5)`）内部直接调用普通 `texture()` / `Texture2DSample()` 会导致 2x2 像素 Quad 偏导数（`ddx`/`ddy`）在边缘断裂产生黑边噪点；分支内采样应显式使用 `textureLod()` / `SampleLevel` 或在分支外先算出 UV 导数传入 `textureGrad()` / `SampleGrad`。

## 4. 破解二进制节点图盲区（Code-as-Bridge）与 Godot `light()` 阶段铁律

- **UE5 材质图的文本化桥接（Code-as-Bridge）**：
  - 纯二进制 `.uasset` 材质连线既无法在 Git 中直观 Diff，也容易让无 MCP 连接的 Agent 变成盲人。
  - **最佳实践**：将复杂的核心数学算式（如自定义 PBR 近似、视差步进、程序化噪声混合、风场解算）抽离到工程插件的纯文本 **`Shaders/Private/*.ush`** 头文件中（通过模块 `AddShaderSourceDirectoryMapping` 映射虚拟路径），再用极简的 `MaterialFunction` 包装暴露给美术连线；批量搭建或修改材质节点图与材质实例时，优先通过 **`unreal.MaterialEditingLibrary` Python 脚本**或 **Unreal MCP** 确定性生成，让核心逻辑 100% 留在可版本控制的文本代码里！
- **Godot 4 代码优先与 `light()` 函数大坑（AI 最高频错误）**：
  - 除程序化天空等极少数需要直观预览非线性流的场景外，在 Godot 4 中**一律编写 `.gdshader` / `.gdshaderinc` 纯文本代码**，不要用功能受限且难 Diff 的 `VisualShader`。
  - **严禁在 `fragment()` 里硬写假光照**：很多模型写卡通色阶（Toon/Cel Shading）或各向异性高光时，习惯在 `fragment()` 里写死一个 `uniform vec3 light_dir` 做 `dot(NORMAL, light_dir)`，导致场景里的真实多光源、点光源衰减、投射阴影（Shadow Attenuation）全部失效！凡涉及自定义受光响应，**必须写在逐光源、逐像素执行的 `light()` 函数中**，使用内置 `LIGHT`、`VIEW`、`NORMAL`、`ATTENUATION`、`LIGHT_COLOR` 计算，并用 `+=` 累加到 `DIFFUSE_LIGHT` 与 `SPECULAR_LIGHT`（禁止用 `=` 覆盖前面光源的贡献），同时注意漫反射项按能量归一化除以 `PI`（`/ PI`）！
