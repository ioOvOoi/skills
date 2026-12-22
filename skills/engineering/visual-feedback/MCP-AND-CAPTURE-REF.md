# MCP 实时编辑器桥接与离屏抓图实现参考

AI Agent 在游戏开发中最致命的弱点是**运行时眼盲（Runtime-Blindness）**：只改磁盘上的代码文本，看不见视口里的法线翻转、UV 撕裂、过曝泛光或编译报错。按以下优先级建立实时视觉与编辑器反馈通道。

## 1. 已连接 MCP (Model Context Protocol) 时的五步安全事务纪律

当检测到当前会话已挂载引擎或 DCC 的 MCP 工具（如 UE 5.8+ 官方 `Unreal MCP` `http://127.0.0.1:8000/mcp`、Godot 4 `godot-mcp` / `Godot AI Bridge`、Blender 5.1+ 官方 `Blender MCP` 或社区版 `blender-mcp`）时：

1. **落盘退路先行（Commit / Branch First）**：由于 MCP 直接操作运行中的编辑器内存与实时关卡状态，批量改动前必须确认当前处于干净的 Git 提交或实验分支上。
2. **先读后写（Read Scene State Before Write）**：修改任何材质实例、灯光、节点树或选中物体前，先调用只读查询工具（列出当前关卡 Actor / 场景树节点、当前材质参数与控制台最新错误日志），绝不闭眼盲刷。
3. **小步可逆操作（Single Reversible Step）**：每次执行原子级变更，利用 MCP 立即读取材质编译器输出或运行日志，确认零编译报错后再推进下一步。
4. **抓图多模态自检（Capture & Inspect Image）**：调用 MCP 视口截图或离屏渲染接口输出 PNG，随即使用 Agent 自身的图像读取工具（如 Read / View Image）亲自审视画面，不要把明显全黑、全紫（丢失材质）或爆红报错的半成品直接甩给人类。
5. **保存后核对磁盘 Diff（Save & Audit Diff）**：在编辑器保存修改后，运行 `git status` / `git diff` 核查磁盘上实际改动了哪些文件（确认未意外波及无关的共享关卡或二进制锁文件）。

## 2. 无 MCP 时的无头 / 命令行自动抓图回退方案

即使没有开启常驻编辑器 MCP，也绝不退回纯盲写！利用各工具的无头渲染命令在 2~5 秒内吐出验证图：

- **Godot 4 自动抓帧**：
  编写极简测试场景脚本等待 2~3 帧渲染稳定（`await RenderingServer.frame_post_draw`），调用 `get_viewport().get_texture().get_image().save_png(out_path)` 后 `get_tree().quit()`（临时路径跨平台处理：Windows 使用 `$env:TEMP\ta_verify.png` 或 `OS.get_environment("TEMP").path_join("ta_verify.png")`，POSIX 使用 `/tmp/ta_verify.png`）；或使用 `godot res://ta/gym/lookdev_gym.tscn --write-movie <temp_dir>/frame.png --fixed-fps 60 --quit-after 3` 捕获画面与全部 Shader 编译报错日志。注意：`--write-movie` 传入 `.png` 路径时会生成带帧号的 PNG 序列（如 `frame00000000.png`）与伴随 `.wav` 音频且要求父目录已存在；同时 `--write-movie` 与 `RenderingServer.frame_post_draw` 在纯 `--headless` Dummy 渲染驱动下**不能出图**，需要真实 GPU 窗口/离屏上下文（Windows 可走后台窗口，Linux 无显示器环境需配合 `xvfb-run`）。
- **Blender 后台快速出图 (`blender -b`)**：
  在脚本中将渲染引擎设为 `BLENDER_EEVEE`（Blender 4.1 及以前、5.0+）、`BLENDER_EEVEE_NEXT`（仅 Blender 4.2-4.5，5.0+ 已移除）或 `BLENDER_WORKBENCH`（开启法线/MatCap/UV 棋盘格），对目标模型架设三点光照相机（正前 45 度 + 掠射逆光 + 线框叠加），输出 `1024x1024` PNG 到临时目录（Windows 使用 `$env:TEMP\blender_verify.png` 或 Python `tempfile.gettempdir()`，POSIX 使用 `/tmp/blender_verify.png`；全程耗时通常 < 3 秒）。
- **Unreal Engine 5 自动化截图**：
  禁用 `-NullRHI`，改用完整编辑器模式运行 `UnrealEditor-Cmd.exe "<Project>.uproject" -ExecutePythonScript="<Script>.py" -unattended -nop4 -nosplash`（区别于纯资产数据检查的 `-run=pythonscript -NullRHI` Commandlet）。调用 `unreal.AutomationLibrary.take_high_res_screenshot` 属于异步请求，脚本不能立即退出，须使用 `@unreal.AutomationScheduler.add_latent_command` 等待 `task.is_task_done()` 后再结束；也可改用 `SceneCaptureComponent2D` 导出 RenderTarget 到临时目录 PNG。
- **ComfyUI / Houdini 预览图**：
  ComfyUI 直接从 `/view` 接口拉取输出贴图并用 Python `Pillow` 拼接一份 `2x2` 平铺接缝检查图（把原图向右下平移 50% 置于中心，接缝立刻暴雷在图片正中央！）。

## 3. 技术美术 2x2 四宫格诊断拼图（Diagnostic Quad）

单张开了 ToneMapping、Bloom 和复杂环境光的最终画面（Beauty Pass）很容易掩盖底层 PBR 数据错误。排查材质、生成贴图或法线烘焙质量时，优先输出或依次截取以下四视图交由多模态视觉检查：

1. **左上 - Beauty Lit（主光 + 强掠射逆光）**：检查菲涅尔边缘高光连续性、粗糙度层次与阴影过渡；
2. **右上 - BaseColor / Albedo Unlit**：检查反照率是否残留烘焙死黑阴影或过曝白斑，色彩明度是否落在 PBR 物理合理区间；
3. **左下 - World / Tangent Normal**：检查法线方向是否平滑、硬边切角有无黑边破面、绿通道（Y+/Y-）凹凸朝向是否与光源方向一致；
4. **右下 - Roughness / Wireframe / UV Checker**：检查 ORM 通道是否因误开 sRGB 导致全黑过油、拓扑布线密度是否均匀、UV 是否存在局部严重拉伸或重叠。
