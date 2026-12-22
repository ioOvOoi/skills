# UE5 与 Godot 4 无头资产校验器实现模式参考

编写资产校验脚本时，必须保证脚本**既能在编辑器内被美术师一键触发并定位到具体问题资产，又能在命令行（Headless / CI / Pre-submit）无头运行，并通过非零退出码（Exit Code != 0）或外层脚本判红的报告阻断脏资产入库**。

## 核心设计原则：纯规则内核 + 薄引擎适配器

不要把校验规则（如前缀正则、最大分辨率表、LOD 阈值计算）和引擎弹窗 UI 揉成一团：
1. 把**纯规则判定**抽出为独立的数据结构与函数（接收提取好的资产元数据字典/结构体，返回 `List[ValidationIssue]`，包含 `asset_path`、`rule_id`、`severity`、`message`、`suggested_fix`）。这一层可用纯测试秒级覆盖。
2. 引擎适配器只负责遍历工程目录提取元数据，并将 `ValidationIssue` 转发给控制台日志、JSON 报告或编辑器消息面板（UE Message Log / Godot Output Panel）。

## 模式 A：Unreal Engine 5 Python 校验脚本

按是否需要渲染 GPU 上下文，严格拆分两类命令：

1. **纯资产校验 Commandlet（`-run=pythonscript`）**：

```bash
UnrealEditor-Cmd.exe "<ProjectPath>.uproject" -run=pythonscript -script="<ScriptPath>.py" -unattended -nop4 -nosplash -NullRHI
```

   注意：在 UE5 的 `-run=pythonscript` 中，Python 的 `sys.exit(1)` 或未捕获异常默认**不会**将非零退出码传给 OS！推荐将 `ValidationIssue` 写出为 JSON 报告由外层脚本（PowerShell / Python / CI）解析判红；若确需从进程层返回非零码，则由 C++ 暴露桥接函数调用 `FPlatformMisc::RequestExitWithStatus(true, 1)`。

2. **涉及截图 / 渲染抓取的自动化任务**：

   禁用 `-NullRHI`，改用完整编辑器模式运行 `-ExecutePythonScript="<ScriptPath>.py"`（例如 `UnrealEditor-Cmd.exe "<ProjectPath>.uproject" -ExecutePythonScript="<ScriptPath>.py" -unattended -nop4 -nosplash`）。`unreal.AutomationLibrary.take_high_res_screenshot` 是异步请求，须使用 `@unreal.AutomationScheduler.add_latent_command` 等待 `task.is_task_done()` 后再退出，详见 `visual-feedback` 的 `MCP-AND-CAPTURE-REF.md`。

关键检查点提取参考（`unreal` Python API）：
- 使用 `unreal.AssetRegistryHelpers.get_asset_registry()` 优先基于 **AssetData / Tag 元数据**做第一轮快速筛选，只对命中目标目录或类型的资产调用 `get_asset()` 加载进内存，避免一次性加载全工程几万个资产撑爆内存。
- **贴图 (`unreal.Texture2D`)**：检查 `blueprint_get_size_x()` / `blueprint_get_size_y()` 是否符合 2 的幂次或 BC 4x4 块对齐；检查法线与 ORM/Mask 贴图的 `srgb` 属性必须为 `False` 及 `compression_settings`（如 `TC_NORMALMAP`、`TC_MASKS`）。
- **静态网格 (`unreal.StaticMesh`)**：检查 `get_num_lods()`、顶点数/三角面数上限、是否启用了项目要求的 Nanite 设置、是否存在空材质槽或直接引用了非 `MI_` 的底层测试材质、Lightmap UV 索引越界。
- **骨骼网格 (`unreal.SkeletalMesh`)**：检查骨骼总数、单顶点最大蒙皮权重数（超过 4 权重在移动端退化成本）、缺失物理资产（Physics Asset）引用。
- 命令行模式下发现 `ERROR` 级别问题时，清晰打印 `[ASSET-FAIL] <package_path> (<rule_id>): <how to fix>`，并同步写入汇总 JSON 报告供外层脚本判红（或经 C++ 调用 `FPlatformMisc::RequestExitWithStatus(true, 1)`）。

## 模式 B：Godot 4 Headless `SceneTree` 校验脚本

无需打开 GUI 即可在 1~2 秒内扫完整个 `res://` 工程并返回退出码：

```bash
godot --headless -s res://addons/ta_validator/validate_cli.gd
```

实现骨架要点（继承 `SceneTree`）：
- 在 `_init()` 中递归扫描目标资产目录（跳过 `.godot/`、`addons/` 第三方库及 `.import` 内部缓存），收集待检 `.tscn`、`.tres`、`.gdshader` 与贴图 `.import` 配置文件。
- **贴图导入参数无需解码大图**：直接用 `ConfigFile` 解析 `<texture>.png.import` 中的 `[params]` 区块（如 `compress/mode`、`compress/normal_map`、Mipmap 开关、尺寸上限），速度比加载 `Texture2D` 快一个数量级且在 `--headless` 无 GPU 环境下 100% 可靠！
- **场景与资源 (`.tscn` / `.tres`)**：检查命名规范（如 `snake_case`）、是否存在失效的外部引用（通过 `ResourceLoader.get_dependencies(path)` 解析并检查依赖文件是否真实存在）、`ShaderMaterial` 是否遗漏必填纹理参数、Mesh 表面数（Surface Count / Draw Call 拆分过多）。
- 汇总输出所有违规项后调用 `quit(1 if error_count > 0 else 0)`，让终端、Git Hook 和 Agent 一眼获得红/绿信号。

## 模式 C：Blender & Houdini 导出前无头自检（Shift-Left）

- **Blender (`blender -b --factory-startup --python-exit-code 1 -P validate_blend.py -- <file.blend>`)**：
  直接遍历 `bpy.data.objects` 与 `bpy.data.meshes`（零 `bpy.ops` 调用），检查 `obj.scale` 是否严格为 `(1.0, 1.0, 1.0)`、轴心偏移、是否存在大于 4 边的 N-gon、UV0 是否存在、自定义法线数据层（`has_custom_normals`）与顶点色属性名是否符合目标引擎契约；发现 Error 时打印修复指引并直接 `raise` 未捕获异常（若底层触发 `SystemExit`，需转为 `RuntimeError` 再抛出），不要依赖 `try...except` + `sys.exit(1)`。
- **Houdini (`hython validate_hda_output.py <hip_or_hda>`)**：
  通过 `hou` 读取输出 SOP 节点的 `geometry()`，秒级断言点数非零、不包含残留的内部临时属性、法线 `N` 无零长度退化向量、且同时产出了配套的 `.manifest.json`。

## 模式 D：ComfyUI PBR 贴图与 Git LFS 提交前门禁

- **ComfyUI 贴图 PBR 合规校验（纯 Python + Pillow/NumPy 秒级检查）**：
  1. **无缝平铺接缝检测**：先将图像数组转为 `np.float32` 或 `np.int16`（防止 `uint8` 减法下溢回绕），再计算贴图左右边缘列 `abs(arr[:, 0] - arr[:, -1])` 与上下边缘行均方梯度，若远高于图像内部相邻像素平均梯度，说明漏开了 Seamless Tiling，直接判红报警；
  2. **Albedo 去光影明度门禁**：检查 `*_BC` / `*_Albedo` 贴图是否存在大面积低于 `30/255`（残留死黑阴影）或高于 `240/255`（残留高光过曝）的像素比例超标（电介质 sRGB 安全区间统一为 `30~240`）；
  3. **高度图位深与法线手性核对**：位移/高度图若为 8-bit 报警提示阶梯伪影风险；核对配套 `.manifest.json` 声明的法线 Y+/Y- 手性与目标引擎（Godot Y+ vs UE5 Y-）一致。
- **Git LFS 防爆仓预提交检查（Pre-commit Hook）**：
  运行 `git diff --cached --name-only --diff-filter=ACMR` 并将路径通过管道传入 `git check-attr filter --stdin`：
  1. 凡暂存了 `.safetensors`、`.ckpt`、`.pth`、`*.blend1`、`backup/*.hip*` 等黑名单大文件，立即红灯阻断提交；
  2. 凡暂存了大于 512KB 的二进制文件但 `filter` 属性不是 `lfs`，立即红灯阻断并提示先补 `.gitattributes` 再 `git add`！
