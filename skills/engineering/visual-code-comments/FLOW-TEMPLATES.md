# 跨语言代码内嵌流程图注释模板库

技术美术习惯看连线图（Material Graph / Houdini SOP / Blender Nodes / ComfyUI）。在纯文本代码里嵌入流程图时，**最大的排版坑是中英文混排导致“封闭四方框右边框错位”**（不同 IDE 里中文字符宽度与制表符不一样，封闭右竖线必歪）。

**铁律：一律采用“左脊柱开放式（Left-Spine Open-Right）”或“单行水平信号链”，彻底不画封闭右竖墙！** 在 VS Code、Rider、Godot 内置脚本编辑器、Blender 脚本窗和 Houdini VEX 编辑器里 100% 严丝合缝。

## 模板 1：Shader 信号、坐标空间与通道打包图（`.gdshader` / `.ush` / `.hlsl`）

看 Shader 最痛苦的是不知道当前变量在什么坐标空间、值域是 `[0,1]` 还是 `[-1,1]`、贴图 RGBA 各自塞了什么。把这些直接标在流图连线上：

```glsl
// ============================================================================
// [Shader Flow] 岩壁积雪与潮湿混合 (Rock Snow & Wetness Blend)
//
//   [Vertex 阶段]
//     NORMAL ──(normalize(MODEL_NORMAL_MATRIX * NORMAL).y)──> v_world_up [World Y, -1..1]
//                                                  │
//   ==================== varying 插值过界 ====================
//                                                  ▼
//   [Fragment 阶段]
//     tex_orm.rgb ──> R:AO | G:Roughness | B:Metallic (Linear, 非 sRGB!)
//                          │
//     v_world_up + tex_height.r ──> [高度软阈值遮罩 snow_mask: 0..1]
//                                        │
//                                        ├─(snow_mask > 0)──> 覆盖积雪 Albedo & 法线平坦化
//                                        └─(wetness > 0)────> 孔隙压暗 BaseColor & 压低 Roughness
//
//   [Light 阶段]
//     LIGHT + ATTENUATION ──> 自定义双色阶边缘透射补偿 ──> DIFFUSE_LIGHT
// ============================================================================
```

代码块内部再用简短的锚点注释（如 `// --- [1] 高度软阈值遮罩 ---`）与顶部的流程图节点一一对应，扫一眼图就能秒跳到目标行！

## 模板 2：Houdini VEX 属性数据流（`.vex` / Attribute Wrangle）

标明输入属性类型（`v@`, `f@`, `i@`, `p@`）、运行层级（Run Over: Points / Primitives / Detail）与输出契约：

```c
// [VEX Flow | Run Over: Points] 悬崖边缘磨损与植被生长权重烘焙
//
//   f@curvature [0..1] ──┬──(remap + ramp)──> @Cd.r : 边缘磨损遮罩 (Edge Wear)
//   v@N (World) . +Y  ───┼──(smoothstep)────> @Cd.g : 顶部积苔权重 (Moss Mask)
//   f@ao_baked [0..1] ───┴──(clamp)─────────> @Cd.b : 缝隙环境光遮蔽 (Cavity AO)
//                                               │
//                                               ▼
//                                    导出至引擎 VertexColor RGB (Alpha 留 1.0)
```

## 模板 3：Blender / Houdini / UE Python / ComfyUI 跨工具管线流（`.py` / `.gd`）

用来讲清楚多步骤批处理脚本的状态跳转、异常拦截出口（未捕获异常配合 `--python-exit-code 1`）与落盘产物：

```python
# =============================================================================
# [Pipeline Flow] AI 3D 原始 GLB -> Blender 自动清洗烘焙 -> Godot 资产交付
#
#   raw_ai.glb
#     │
#     ├─> [1. 流形清理 & 底部轴心归零 (bpy.data / bmesh)]
#     │       └── (顶点数 == 0 或非流形破损严重) ──> [ERROR: raise RuntimeError + --python-exit-code 1]
#     │
#     ├─> [2. 低模减面 + 重展干净 UV0]
#     │
#     ├─> [3. 高模 -> 低模烘焙 (Albedo 去光影 / Normal Y+ / ORM 线性打包)]
#     │
#     └─> [4. 导出 clean.glb + asset.manifest.json] ──> 触发 asset-validation
# =============================================================================
```

## 模板 4：复杂条件分支与 LOD / 平台降级决策树

当函数内部有多层画质档位、距离衰减或回退逻辑时，在分支入口画一棵 5 行决策树：

```gdscript
# [Decision Tree] 地表材质距离分级采样策略
#   camera_dist
#     ├─ < 15m (近景) ──> 三平面投影 (3x Texture Tap) + 微细节法线混合
#     ├─ 15m ~ 60m   ──> 单次 UV 采样 + 世界噪声破除重复感 (Macro Breakup)
#     └─ > 60m (远景) ──> 仅采样烘焙好的低频 RVT / 顶点色基调 (0 Detail Tap)
```
