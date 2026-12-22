# Houdini / Blender 至 UE5 & Godot 4 跨软件管线参考

编写跨 DCC 与游戏引擎的自动化脚本、HDA 或导出器时，严格按本表核对空间手性、尺度单位与无头运行铁律，严禁让美术师每次进引擎手动填 `Scale = 100` 或翻转法线。

## 1. 四端坐标系与尺度契约总表

| 软件 / 引擎 | 手性 (Handedness) | 上方向 (Up) | 前方向惯例 | 默认世界单位 | 导出对策 |
| --- | --- | --- | --- | --- | --- |
| **Houdini** | 右手系 (RH) | **+Y Up** | +Z / -Z | **1 unit = 1 m** | 进 Godot 4 尺度 1:1；进 UE5 需缩放 100 倍并做 Y/Z 轴与手性转换（Houdini Engine / Labs FBX ROP 自动处理，自写脚本必须显式转换） |
| **Blender** | 右手系 (RH) | **+Z Up** | -Y Forward | **1 unit = 1 m** | 进 **Godot 4** 优先走 **glTF 2.0 (`.glb`)**（自动转 +Y Up 1:1 米制，最稳）；进 **UE5** 走 FBX / USD（Apply Scalings = `FBX_SCALE_NONE` / Unit Scale 1.0 配合 `-Y Forward, Z Up` 或统一由导出器预冻变换） |
| **Godot 4** | 右手系 (RH) | **+Y Up** | -Z Forward | **1 unit = 1 m** | 原生完美匹配 glTF 2.0 与 Houdini 米制尺度 |
| **Unreal Engine 5** | 左手系 (LH) | **+Z Up** | +X Forward | **1 unit = 1 cm** | 法线绿通道默认 **Y- (DirectX)**；导入前确认网格轴心位于底部中心且 `Scale = (1,1,1)` |

## 2. Houdini (`hou` / VEX / HDA / `hython`) 自动化铁律

- **计算走 VEX，编排走 Python (`hou`)**：
  - **严禁**在 Python SOP 或 `hython` 脚本里写 `for pt in geo.points():` 逐点遍历几万个顶点/面（慢上百倍）！几何属性计算、法线重算、UV 打包权重、顶点色编码一律生成或调用 **VEX (`Attribute Wrangle` / `.vex` 头文件)** 或原生 C++ SOP 节点；Python 只负责参数驱动、节点连接、ROP 批量触发与文件元数据调度。
- **深模块 HDA 设计（Deep HDA Interface）**：
  - 遵循 `codebase-design`：HDA 顶层面板只暴露美术师/关卡策划关心的语义参数（如 `RoadWidth`、`WearSeed`、`TargetLODPolycount`），严禁把内部几十个 `attribwrangle` 的临时阈值直接 Promote 到顶层。
  - 所有传入引擎的属性统一建立明确命名与清理节点（`Attribute Delete`）：导出前彻底清掉内部临时属性，只保留契约属性（如 `N`, `uv`, `uv2`, `Cd`, `Alpha`, `unreal_material` 或 Godot `custom0`）。
- **VAT（Vertex Animation Textures）与程序化资产交付**：
  - 导出 VAT（刚体破碎 RBD、流体网格、软体）时，必须成套输出“高精度位置/旋转 EXR 或 HDR 贴图（关闭压缩与 sRGB；位置/旋转 EXR 默认使用 `Nearest` / Point 过滤，避免插值出无效四元数与位置伪影，仅当导出器明确约定帧间插值时才使用 Bilinear）+ Bound Min/Max 元数据 JSON + 归一化 UV2 静态网格”，由引擎侧自动化脚本一键回填材质实例参数，绝不让美术手抄 Bound 极值数字！
- **无头命令行闭环 (`hython`)**：
  - 验证 HDA 或批处理 ROP 时，使用 `hython script.py` 无头加载 `.hip`/`.hiplc` 或 `.hda`/`.hdalc`，触发 ROP `render()` 并检查输出网格点数、包围盒与属性完整性。
- **Git / Git LFS 管理 HDA**：
  - 二进制 `.hip` / `.hiplc` / `.hda` / `.hdalc` 必须纳入 Git LFS 并视作不可合并二进制文件；若某核心 HDA 需要做细粒度代码文本 Diff，可使用 Houdini `hotl -X` 将 HDA 展开为目录模式（编辑后用 `hotl -l` 重新打包为 `.hda`），或把核心 VEX 抽离为仓库内的独立 `vex/include/*.h` 纯文本文件（通过 `HOUDINI_VEX_PATH` 引用）！

## 3. Blender (`bpy` / `bmesh` / Geometry Nodes) 自动化铁律

- **彻底戒掉 `bpy.ops` 上下文依赖症（#1 崩溃根源）**：
  - `bpy.ops.*` 强依赖当前鼠标激活的 3D 视口、选区与编辑模式（`Context Poll Failed`），在 `blender -b`（无头后台模式）下十有八九直接报错崩溃！
  - **正面做法**：优先直接操作 **`bpy.data`**（`bpy.data.meshes`、`bpy.data.objects`、`bpy.data.materials`）、**`bmesh`**（离线拓扑编辑、UV 与顶点色层读写）以及 `obj.to_mesh()` / `depsgraph`（获取 Geometry Nodes 修改器求值后的真实网格）。仅在极少数只有 Operator 才开放的导出入口（如 `bpy.ops.export_scene.gltf` / `fbx`）处，显式清理并精确传入 `use_selection=True` 或使用 `with bpy.context.temp_override(...):`。
- **无头运行隔离用户插件干扰**：
  - 跑自动化测试或批处理转换时，使用 `blender -b --factory-startup --python-exit-code 1 -P tool.py -- --input a.blend`（若依赖特定目标插件再显式 `addon_enable`），防止本机个人启动文件里的第三方插件污染批处理结果。脚本内遇到失败或异常直接 `raise` 未捕获异常（若底层触发 `SystemExit`，需将其转为 `RuntimeError` 再抛出），不要依赖 `try...except` + `sys.exit(1)`（**必须配合 `--python-exit-code 1` 与未捕获异常，才能让 Blender 稳定返回非零退出码！**）。
- **自定义法线与顶点色安全**：
  - 风格化卡通面部修型法线（Custom Split Normals）或烘焙顶点色（Color Attributes：注意 Blender 3.2+ `Byte Color` sRGB vs `Float Color` Linear 差异！）导出到 UE5 / Godot 4 前，必须核验导出器勾上了 Custom Normals 与 Vertex Colors 且通道未发生二次伽马转换。
