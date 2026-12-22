## What it does

`shader-lookdev` 承载 UE5（HLSL / `.ush` / `.usf` / Material Graph）与 Godot 4（`.gdshader` / `.gdshaderinc` / Compositor Compute）生产级着色器的开发与性能优化纪律。它要求把材质当成给美术师用的深模块：只暴露语义清晰、带安全边界的艺术参数，用严格的变体门禁、顶点阶段前移与防 `NaN` 数值保护保证画面在极端光照下稳定可控。

它拒绝“Shadertoy 式炫技堆公式”：没有明确通道打包、采样预算、精度核验和 Lookdev Gym 多光照验收口径的着色器代码不算完成。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/shader-lookdev`，也会在编写、修改、审查或优化 Shader、材质节点架构、后处理和特效材质时自动加载。

| 场景 | 选用技能 |
| --- | --- |
| 编写或优化 `.gdshader`、`.ush`、母材质参数接口与 GPU 成本 | `shader-lookdev` |
| 想先同屏对比三套视觉风格或算法手感再定方案 | [prototype](./prototype.md)（Lookdev 分支） |
| 已经出现闪烁黑块、Bloom 泛光核爆或远景抖动需要查根因 | [diagnosing-bugs](./diagnosing-bugs.md) |
| 只是想给复杂旧 Shader 补顶部流程图注释、不改逻辑 | [visual-code-comments](./visual-code-comments.md) |

## Prerequisites

- 涉及具体工程时，建议已有 `docs/agents/ta-stack.md`（确认目标渲染器如 Forward+ vs Mobile、帧预算与 Lookdev Gym）以及 `GLOSSARY.md` / `docs/adr/` 中的贴图打包约定。
- 跨引擎坐标空间与 API 对照随技能附带于 [UE-GODOT-CHEATSHEET.md](../../skills/engineering/shader-lookdev/UE-GODOT-CHEATSHEET.md)。

## 生产级五大硬纪律

1. **美术师优先的窄接口**：暴露 `EdgeWearContrast` 这类艺术语义而非 `PowExponent_B`，Godot 必带 `group_uniforms`、`source_color`、`hint_range`，UE 必设合理分组与默认可用值；逐物体变化走 Custom Primitive Data 或 `instance uniform`，避免狂建 MID 破坏合批。
2. **静态开关变体门禁**：只省几条 ALU 指令的开关一律改用连续标量参数；只有整块高开销分支（如多步 POM、Triplanar）才开静态开关或拆分成兄弟母材质。
3. **带宽优先与顶点前移**：物体级变换、距离衰减、风场基础相位放进顶点阶段或 Custom UV；非色彩贴图关闭 `sRGB`；严控 Masked（`discard`）在 TBDR 与 Nanite 上的 Overdraw。
4. **数值安全防 NaN**：保护 `pow(max(x, 1e-5), y)`、零向量 `normalize`、`acos`/`asin` 输入截断与除法分母下界；时间累加量进三角函数前做周期折叠防精度崩溃。
5. **Lookdev Gym 量化验收**：交代正午直射、纯阴天漫反射、强逆光掠射角和运动 TAA/TSR 鬼影四项检查，并给出采样器数量与引擎 Profiler 核对方法。

## Common questions

**小效果也要拆静态开关、建独立测试关吗？**

不需要拆静态开关：恰恰相反，本技能禁止为小效果新增静态开关。单点微调可以直接在当前测试场景里用标量参数验证，但正午/阴天/逆光和 `NaN` 防护依然要检查，因为 `pow(0, 0)` 不会因为效果小就不爆炸。

**Godot 4.3+ 的 `CompositorEffect` 后处理也能用 `.gdshader` 写吗？**

不能混为一谈。`CompositorEffect` 的全屏渲染后处理主要运行 GLSL Compute Shader 与 `RenderingDevice` API，而非普通材质 `.gdshader`。改写后处理前务必核对 [UE-GODOT-CHEATSHEET.md](../../skills/engineering/shader-lookdev/UE-GODOT-CHEATSHEET.md) 中的管线差异。

**为什么写完 Shader 还要联动抓图和流程图注释？**

因为盲写文本最容易漏掉绿通道法线反相、误开 `sRGB` 导致的油腻感或坐标空间混用。交付前会联动 [visual-feedback](./visual-feedback.md) 做零报错编译与 2x2 四宫格看图自检，并在多阶段文件顶部按 [visual-code-comments](./visual-code-comments.md) 附上左脊柱信号流图。

## It's working if

- 参数面板里的名字和范围是美术师能直接拖拽出合理结果的语义滑条，新建空白实例赋给白模既不发黑也不炸白。
- 代码里的 `pow`、`normalize`、`acos`、除法分母和 `TIME` 周期折叠都有明确的数值下界或截断保护。
- 说明里列清了贴图采样器数量、关键阶段开销（Vertex vs BasePass Pixel）以及在 Shader Complexity / Visual Profiler 中的复核入口。
- 复杂多阶段 `.gdshader` / `.ush` 顶部附有标注了坐标空间与通道拆包的左脊柱流图，且交付前已完成编译验证（并附抓图证据或清晰的 30 秒人工验视清单）。

## Where it fits

**角色**：底层专业纪律（Model-invoked Reference），支撑快车道、标准生产流与审查环节。

**相邻技能**：与 [visual-feedback](./visual-feedback.md)（看图验效）、[visual-code-comments](./visual-code-comments.md)（节点图式流图注释）协同工作，并在 [implement](./implement.md)、[prototype](./prototype.md) 与 [code-review](./code-review.md) 中被调用。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/shader-lookdev/SKILL.md)。
