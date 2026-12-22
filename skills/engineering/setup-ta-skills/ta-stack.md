# 技术美术全栈环境与 Git LFS 资产契约 (TA Stack)

所有工程技能在探索、修改或验证本仓库时，必须首先遵守本文件记录的引擎、DCC、ComfyUI 与 Git LFS 读写边界。

## 引擎、DCC 与生成式工具链

- **实时引擎**: {{Engine & Version, e.g. Unreal Engine 5.5 / Godot 4.3 / Dual Engine}}
- **渲染管线与目标平台**: {{Renderer & Target Platforms, e.g. UE5 Deferred DX12 / Godot 4 Forward+ & Mobile Vulkan}}
- **DCC 工具链**: {{Houdini (hython / HDA / VEX / VAT) + Blender (blender -b / bpy / Geometry Nodes)}}
- **AIGC 纹理与图像处理**: {{ComfyUI (API Endpoint e.g. http://127.0.0.1:8188, workflows dir e.g. workflows/comfyui/)}}
- **版本控制**: **Git + Git LFS**（遵循 `.gitattributes` 二进制追踪与 `git lfs locks` 锁机制）

## 无头命令行与服务（Headless CLI & API）入口

供 `/diagnosing-bugs`、`/asset-validation`、`/dcc-comfy-pipeline`、`/tdd` 与 `/implement` 执行秒级自动化闭环：

- **Unreal 无头入口**: `{{e.g. UnrealEditor-Cmd.exe "<Project>.uproject" -run=pythonscript -script=... -NullRHI}}`
- **Godot 无头入口**: `{{e.g. godot --headless -s res://addons/ta_validator/validate_cli.gd}}`
- **Houdini 无头入口 (`hython`)**: `{{e.g. hython tools/houdini/run_hda_batch.py}}`
- **Blender 无头入口**: `{{e.g. blender -b --factory-startup -P tools/blender/export_batch.py -- ...}}`
- **ComfyUI 服务地址与工作流目录**: `{{e.g. http://127.0.0.1:8188 | workflows/comfyui/*.api.json}}`
- **标准校准测试场 (Lookdev Gym)**: `{{e.g. /Game/TA/Gym/L_Lookdev_Gym 或 res://ta/gym/lookdev_gym.tscn}}`

## 资产读写与 Git LFS 安全红线（铁律）

1. **二进制资产零文本篡改**:
   - `.uasset`、`.umap`、`.blend`、`.hip`/`.hiplc`、`.hda`/`.hdalc` 以及贴图模型二进制文件**严禁**由 Agent 直接进行文本编辑或字节拼接。
   - 修改 UE 资产走 `unreal` Python / C++ / `.ini` / `.ush`；修改 Blender 走 `blender -b -P` (`bpy.data`/`bmesh`)；修改 Houdini 走 `hython` (`hou`) 或独立纯文本 `.vex` 头文件；修改 Godot `.tscn`/`.tres` 严禁破坏 `uid://` 与 `ext_resource` 索引。
2. **Git + Git LFS 洁净防爆仓纪律**:
   - 提交二进制新文件前必须确认后缀已被 `.gitattributes` `filter=lfs` 覆盖（防止大二进制以裸 Git Blob 入库拖死克隆速度）；涉及 `lockable` 二进制资产前检查 `git lfs locks`。
   - **严禁提交黑名单**：ComfyUI 模型权重（`*.safetensors`, `*.ckpt`, `*.pth`, `*.onnx`）及临时 `ComfyUI/output/`、Blender 备份（`*.blend1`, `*.blend2`）、Houdini `backup/*.hip*`、引擎 `Saved/` / `Intermediate/` / `DerivedDataCache/` / `.godot/` 必须在 `.gitignore` 中彻底拦截！
3. **跨软件坐标、法线手性与色彩空间一致性**:
   - 发往 Godot 4 优先走 glTF 2.0（米制 Y-Up + 法线 OpenGL Y+）；发往 UE5 优先走 FBX/USD（厘米制 Z-Up + 法线 DirectX Y-）；ComfyUI 产出的 PBR 贴图必须经过 Albedo 去光影、无缝接缝核验与 ORM 线性通道打包（关闭 sRGB）。

## 默认性能与资源预算基线

- **目标帧率 / 帧耗时**: {{e.g. 60 FPS (16.6ms) on Target GPU}}
- **Shader 与变体约束**: {{e.g. 禁止无审批新增全局 Static Switch；逐实例变化优先走 Custom Primitive Data / instance uniform}}
- **贴图与高度图规范**: {{e.g. ORM 通道打包 (R=AO, G=Roughness, B=Metallic)，置换/高度图使用 16-bit PNG/EXR}}

## MCP 实时编辑器桥接状态 (Live MCP Bridges)

- **已配置 / 可用的 MCP 服务**: `{{e.g. Unreal MCP (127.0.0.1:8000/mcp) / godot-mcp / blender-mcp / 暂未启用（自动走 Headless CLI 抓图回退）}}`
- **视觉验证策略**: 修改 Shader、贴图或程序化网格后，默认触发 `/visual-feedback` 输出诊断图自检。

## 美术风格锚点与资产分级预算 (Art Pillar & Tiered Budgets)

防止不同 AI 会话画风漂移或拿主角预算做远景碎石：

- **项目美术风格基调**: `{{e.g. 写实次世代 PBR / 风格化手绘 PBR / 三渲二卡通 Cel-Shading}}`
- **ComfyUI 风格锚点（若使用）**: `{{e.g. 固定基础大模型 + Style LoRA 权重 0.8 + 电介质 Albedo 明度 30~240 sRGB}}`
- **分级资产预算参考**:
  - **Hero（主角 / 核心近景特写）**: `{{e.g. 贴图 <= 2K~4K BC7，允许独立细节法线，AI 3D 禁用直出必走人工拓扑}}`
  - **Midground Prop（中景常规交互物件）**: `{{e.g. 贴图 <= 1K~2K ORM 打包，LOD0~LOD2，材质零新增 Static Switch}}`
  - **Background / Foliage（远景散件 / 植被簇）**: `{{e.g. 贴图 <= 512~1K 图集合并，严控 Alpha Overdraw，允许 Houdini/Blender 清洗后的 AI 3D 辅助散件}}`
