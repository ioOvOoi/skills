---
name: dcc-comfy-pipeline
description: "Houdini (VEX/hou/HDA/hython/VAT)、Blender (bpy/bmesh/Geometry Nodes/无头批处理)、ComfyUI (API工作流自动化/无缝PBR贴图生成与去光照打包) 至 UE5 / Godot 4 的跨工具资产管线与 Git LFS 协同规范。当编写或优化 DCC 脚本、HDA、ComfyUI 自动化工作流、模型/贴图跨软件导出导入或配置 Git LFS 资产规则时自动启用。"
---

# DCC & ComfyUI Asset Pipeline (Houdini / Blender / ComfyUI 跨软件管线纪律)

技术美术的核心生产力在于把 **Houdini 的程序化生成**、**Blender 的快速建模烘焙**、**ComfyUI 的受控纹理合成** 与 **UE5 / Godot 4 实时渲染管线** 串成一条无人值守、零手工填表、版本受 Git + Git LFS 严密保护的自动化流水线。

动手编写任何 DCC 脚本、ComfyUI 桥接器或导出导入管线前，先读取项目的 `GLOSSARY.md`、`docs/adr/` 与 `docs/agents/ta-stack.md`，并按所涉工具查阅对应专题参考：

- **Houdini & Blender 坐标系矩阵、VEX/`bpy.data` 无头自动化与 VAT 交付** -> 必读 [HOUDINI-BLENDER-REF.md](HOUDINI-BLENDER-REF.md)
- **ComfyUI API JSON 自动化驱动与 PBR 贴图去光影/法线手性/16-bit 规范** -> 必读 [COMFYUI-WORKFLOW-REF.md](COMFYUI-WORKFLOW-REF.md)

## 跨软件管线五大铁律

### 1. 用显式清单契约（Manifest JSON）连接跨软件接缝

不要让引擎导入脚本靠猜文件名后缀去拼凑材质和网格关系！遵循 `codebase-design` 的接缝原则，DCC（Houdini / Blender）或 ComfyUI 导出器在输出 `.fbx` / `.glb` / `.png` / `.exr` 的同时，并排吐出一份轻量的 `<asset_name>.manifest.json`（记录坐标系、单位比例、VAT 包围盒极值 `bound_min/max`、贴图通道映射、法线 Y+/Y- 手性、生成种子与源 HDA/Blend/Workflow 版本）。引擎侧导入器只认这份清单自动组装材质实例与静态网格配置，彻底消灭人工抄数字。

### 2. 无头优先与正确退出码（Headless-First & Honest Exit Codes）

- **Blender 脚本**：严禁依赖图形界面上下文的 `bpy.ops` 遍历处理数据，一律优先操作 `bpy.data` / `bmesh` / `depsgraph`；在 `blender -b --factory-startup --python-exit-code 1 -P <script.py>` 下运行，脚本内遇到失败或异常直接 `raise` 未捕获异常（若底层触发了 `SystemExit`，需转为 `RuntimeError` 再抛出），不要依赖 `try...except` + `sys.exit(1)`（Blender 仅在收到 `--python-exit-code 1` 且发生未捕获异常时才稳定返回非零退出码）。
- **Houdini 脚本**：几十万顶点的几何运算必须下沉到 **VEX** 或原生 SOP，Python (`hou` / `hython`) 只做节点参数驱动、ROP 调度与清单组装。
- **ComfyUI 脚本**：严格区分画布排版用的 `.ui.json` 与供 `/prompt` 接口执行的 `.api.json`，通过稳定的 `_meta.title` 语义标题定位注入节点而非脆弱的数字键名，并始终锁定 `seed` 保证可复现。

### 3. 尺度、轴向与色彩空间在源头一次归正

- 进 **Godot 4** 优先走 **glTF 2.0 (`.glb`)**（米制右手系 Y-Up 原生契合）；进 **Unreal Engine 5** 优先走规范化 **FBX / USD**（左手系 Z-Up 厘米制，法线绿通道 Y- DirectX）。所有缩放冻结（Apply Scale `1,1,1`）、轴心归底、法线手性翻转必须在导出落盘那一刻自动完成。
- ComfyUI 生成的贴图进入引擎前必须完成 **Albedo 去光影与明度范围收敛**、**无缝平铺接缝校验**、**高度图 16-bit 保真** 以及 **ORM 线性打包（关闭 sRGB）**。

### 4. Git + Git LFS 二进制资产纪律

游戏与 TA 仓库统一运行在 **Git + Git LFS** 下，任何自动化脚本或代码提交都必须严守三条版本控制红线：

1. **文本归 Git，工程二进制归 LFS，大模型权重归 `.gitignore`**：
   - 纯文本（`.gd`, `.gdshader*`, `.tscn`, `.tres`, `.ush`, `.usf`, `.vex`, `.py`, `.cpp`, `.h`, ComfyUI `*.json`, `*.manifest.json`）进常规 Git 享受清晰 Diff；
   - 美术与 DCC 源二进制（`.uasset`, `.umap`, `.blend`, `.hip`, `.hiplc`, `.hda`, `.hdalc`, `.fbx`, `.glb`, `.exr`, `.hdr`, `.png`, `.tga`, `.dds`）必须匹配 `.gitattributes` `filter=lfs diff=lfs merge=lfs -text`；对不可合并的核心源文件（`.uasset`, `.umap`, `.blend`, `.hip*`, `.hda*`）建议附加 `lockable`，改动前先跑 `git lfs locks` 检查文件锁；
   - **绝对禁止**将 ComfyUI 模型权重（`.safetensors`, `.ckpt`, `.pth`, `.onnx`）、Blender 备份文件（`*.blend1`, `*.blend2`）、Houdini `backup/` 自动备份文件、引擎 `Saved/` / `Intermediate/` / `.godot/` 缓存塞进 Git 或 LFS！
2. **禁止并行分支同时改写同一 LFS 二进制文件**：二进制文件没有三方文本合并，拆分任务单（调用 Skill 工具加载 "to-tickets"）与并发构建（调用 Skill 工具加载 "implement-spec"）时必须将触碰同一 `.blend` / `.hda` / `.uasset` 的工作串行化，或将可变逻辑抽成纯文本外部脚本（`.py` / `.vex` / `.ush` / `.gdshaderinc`）再并发开发！

### 5. 管线与 VEX 代码内嵌可视化流图

编写多步骤导出/导入脚本或复杂 Houdini VEX Wrangle 时，遵循 `visual-code-comments` 技能：在顶部用 5~12 行左脊柱流程图画出数据形态流转、单位/手性变换节点与错误退出分支，并在正文配齐 `[1]`、`[2]` 阶段锚点，拒绝无意义的逐行复读注释。
