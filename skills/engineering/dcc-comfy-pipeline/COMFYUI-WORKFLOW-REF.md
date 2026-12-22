# ComfyUI 游戏美术与 PBR 贴图自动化管线参考

将 ComfyUI 接入游戏技术美术管线（如无缝 PBR 材质生成、概念图转三视图/贴图、法线/高度/粗糙度推导、序列帧/特效噪声图批量合成、Blender/UE/Godot 视口联动重绘）时，必须严守工程化确定性与 PBR 物理一致性。

## 1. 严禁混淆两套 JSON：UI Workflow JSON vs API Prompt JSON

这是脚本化驱动 ComfyUI 最常见的翻车点：
- **UI Workflow JSON（画布存档，含 `"nodes": [...]`, `"links": [...]`）**：供人类拖进浏览器画布查看节点连线布局，**不能**直接 POST 给 `/prompt` 接口运行！
- **API Prompt JSON（执行载荷，形如 `{"3": {"class_type": "KSampler", "inputs": {...}}}`）**：在 ComfyUI 开启 Dev Mode Options 后通过 `Save (API Format)` 导出，专供无头脚本调用 `POST http://127.0.0.1:8188/prompt` 执行。
- **工程约定**：在仓库 `workflows/comfyui/` 下成对维护 `<name>.ui.json`（方便人工打开改连线）与 `<name>.api.json`（供管线脚本参数注入），并在节点 `_meta.title` 中使用稳定清晰的语义命名（如 `IN_BasePrompt`、`IN_DepthControl`、`IN_MainSeed`、`OUT_Albedo`、`OUT_ORM`），脚本按 `_meta.title` 查找节点注入参数，而不是硬编码脆弱的数字 ID `"17"`！

## 2. AIGC 贴图进游戏引擎的五大 PBR 硬门禁

直接把扩散模型吐出来的彩色图片塞进 UE5 / Godot 当 BaseColor + 瞎套滤镜转法线，进游戏一打光绝对又脏又油：

1. **BaseColor 去光影（De-lighting & Albedo PBR Range）**：
   - PBR 的 BaseColor/Albedo 严禁残留强烈的单侧烘焙高光与死黑阴影！工作流必须经过去光照节点或频率分离均衡，且基础反照率明度需约束在物理安全区间（电介质 sRGB 约 `30 ~ 240`，绝不出现 `0,0,0` 死黑吞光或 `255,255,255` 过曝）。
2. **无缝平铺（Seamless Tiling）**：
   - 地表/建筑平铺材质必须在采样器/VAE 层启用 Circular Padding（无缝卷积）或经过拼缝消除 Pass，落盘前通过偏移 `0.5 UV`（Offset Half-Wrap）校验十字接缝像素梯度无跳变。
3. **法线贴图绿通道手性（Y+ OpenGL vs Y- DirectX）**：
   - 从高度图或法线估算模型（如 Marigold / Lotus / NormalBAE / DeepBump）产出的法线图，必须明确手性：发往 **Godot 4 / Blender** 保持 **OpenGL (+Y / Green Up)**；发往 **Unreal Engine 5** 必须翻转绿通道 `G = 1.0 - G` 转为 **DirectX (-Y / Green Down)**（或在导入脚本显式设置 UE Python API 属性 `flip_green_channel = True`，对应编辑器 UI 的 Flip Green Channel / C++ `bFlipGreenChannel`），绝不靠肉眼猜凹凸反没反！
4. **通道打包与线性色彩空间（Linear Data & Bit Depth）**：
   - 合成 `ORM`（`R=AO, G=Roughness, B=Metallic`）以及导出高度/位移图（Height/Displacement 强烈建议 **16-bit PNG / EXR**，8-bit 高度图做视差或置换必出阶梯断层！）时，必须保持 1.0 Gamma 线性输出，绝不叠加 sRGB 曲线。
5. **固定种子与溯源元数据（Deterministic Seed & Provenance）**：
   - 管线批处理严禁使用失控随机种子而无法复现微调；每次落盘正式资产贴图旁（或写入 JSON 清单 / PNG 元数据）记录生成所用的 `workflow_api` 版本、固定 `seed` 与关键参数，做到半年后需要扩分辨率或改细节时 100% 可重跑。

## 3. 无头调用与 Git / Git LFS 卫生

- **轻量 API 驱动模式**：通过标准库 `urllib.request` 或 `websocket-client` 连接本地/局域网算力机 `COMFYUI_URL`（默认 `http://127.0.0.1:8188`）：上传输入遮罩/深度图到 `/upload/image` -> 注入 `.api.json` 参数并附带 `client_id` POST 到 `/prompt` -> 轮询 `/history/<prompt_id>` 或监听 `/ws` 完成事件 -> 从 `/view` 拉回成品图像并执行 PBR 校验与通道打包后写入引擎资产目录。
- **Git 仓库绝对红线**：
  - 仓库只提交轻量的 `workflows/comfyui/*.json`、自定义节点清单（Commit SHA / `requirements.txt`）与自动化桥接脚本；
  - **严禁**把 `.safetensors`、`.ckpt`、`.pth`、`.onnx` 等几个 GB 的模型权重以及 ComfyUI 原始草稿 `output/`、`temp/` 目录提交进 Git 或 Git LFS（模型权重会瞬间打爆远端 LFS 配额！）。

## 4. 2026 生产级实战双闭环：视口深度对齐与 AI 3D 强制拓扑清洗

### 闭环 A：引擎白模视口 -> ComfyUI Depth ControlNet + 固定风格锚点 LoRA

解决“AI 生成的贴图/概念设定一股廉价通用 AI 味、和实际关卡几何对不上”的工业界标准做法：
1. **白模视口反哺 ControlNet**：直接从 UE5 / Godot / Blender 抓取真实白模视口图（或直接导出线性 Depth / Normal 缓冲），送入 ComfyUI Depth / Normal ControlNet（推荐控制权重 `0.4 ~ 0.7`），强制生成结果严丝合缝贴合真实关卡体块比例。
2. **全项目锁定 Style Anchor（风格锚点 LoRA）**：在项目的 `ta-stack.md` 或工作流模板中锁定同一个风格 LoRA 及其固定权重区间（通常 `0.7 ~ 0.9`）与色彩脚本调色板；项目周期内严禁随意更换底层风格 LoRA 导致前后批次美术资产画风割裂。
3. **保留人工精修卡点（Human Paint-Over Gate）**：对主角/近景核心资产（Hero Assets），管线应在 ComfyUI 批量抽卡筛选（Cull）与放大（如 `4x-UltraSharp`）之间显式预留 Krita / Photoshop / Substance 人工修图接缝（修补结构瑕疵、对齐项目色板），再自动触发下游 PBR 通道打包与引擎导入。

### 闭环 B：图像/多视图转 3D（Pixal3D / TRELLIS.2 / Hunyuan3D）-> Houdini / Blender 强制清洗门禁

本地开源权重模型（如 **Hunyuan3D**、像素对齐 PBR 3D 模型 **Pixal3D**、**TRELLIS.2**）输出的原始 `.glb` 网格虽然自带初版 PBR 贴图，但存在高密度三角面乱序、UV 碎片化、硬边折角伪影等通病：
- **严明适用红线**：AI 3D 直出仅限用于**前期白模占位（Greybox Blockout）、中远景静态散件（Background Set-Dressing）与概念推演**；**严禁**将未经重拓扑的 AI 网格直接用于需要骨骼蒙皮变形的角色（Deforming Characters）或需要精确尺寸咬合的机械构件！若项目 `AGENTS.md` / `docs/agents/ta-stack.md` 禁止程序化或 AI 造物替代人工 DCC 建模，必须以项目规则为准。
- **进引擎前必过 Houdini / Blender 自动化清洗流水线**：
  1. **网格重构与减面**：送入 **Houdini (`hython`)** 执行 VDB 体素重构/孔洞缝合 + `QuadRemesh` / `PolyReduce` 分级生成 LOD0~LOD2，或送入 **Blender (`blender -b`)** 执行流形清理、底部轴心居中贴地（Bottom-Center Pivot）与碰撞简模自动包裹（UE5 使用 `UCX_` 等前缀；Godot 4 glTF 2.0 使用 `-col` / `-colonly` / `-convcol` / `-convcolonly` 后缀）；
  2. **干净 UV 重展与高模向低模重烘焙**：对清洗后的干净低模重新打包高利用率 UV，将 AI 原始网格上的 BaseColor / Normal / AO 烘焙迁移到干净 UV 上并打包为线性 `ORM`；
  3. **门禁放行**：调用 Skill 工具加载 "asset-validation" 与 "visual-feedback" 完成四宫格检查确认无破面黑斑后，方可写入正式引擎目录。
