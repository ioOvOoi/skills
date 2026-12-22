## What it does

`dcc-comfy-pipeline` 规范 Houdini（VEX / `hou` / HDA / `hython` / VAT）、Blender（`bpy` / `bmesh` / 无头批处理）与 ComfyUI（`.api.json` 工作流驱动、去光影 Albedo、无缝平铺、法线手性转换、16-bit 高度图）向 UE5 / Godot 4 交付的跨软件自动化管线与 Git + Git LFS 协同边界。

它的核心约束是**显式清单契约与无头可退出**：跨软件交接一律并排输出 `<asset_name>.manifest.json`（不让引擎导入器靠猜文件名后缀），所有批处理脚本脱离 GUI 上下文并确保出错时稳定返回非零退出码。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/dcc-comfy-pipeline`，也会在编写或优化 DCC 导出脚本、HDA、ComfyUI 自动化工作流、模型/贴图跨软件导入导出或配置 Git LFS 规则时自动启用。

| 任务 | 选用技能 |
| --- | --- |
| 编写 `hython` / `blender -b` 导出器、VAT 烘焙、ComfyUI `.api.json` 桥接与 Manifest | `dcc-comfy-pipeline` |
| 制定导出前/入库前的几何、贴图与 LFS 拦截规则 | [asset-validation](./asset-validation.md) |
| 先剥离引擎验证一段程序化算法或批处理逻辑对不对 | [prototype](./prototype.md)（Pipeline Logic 分支） |
| 调试导入后模型躺倒、法线反相或 Blender 批处理静默吞报错 | [diagnosing-bugs](./diagnosing-bugs.md) |

## Prerequisites

- 随技能附带两份必读专题手册：[HOUDINI-BLENDER-REF.md](../../skills/engineering/dcc-comfy-pipeline/HOUDINI-BLENDER-REF.md)（坐标系、VEX/`bpy.data`、VAT）与 [COMFYUI-WORKFLOW-REF.md](../../skills/engineering/dcc-comfy-pipeline/COMFYUI-WORKFLOW-REF.md)（API JSON、PBR 去光影与手性规范）。
- 目标工程若已运行 `/setup-ta-skills`，应先阅读 `docs/agents/ta-stack.md` 确认本机 `hython`、`blender` 与 ComfyUI URL。

## 五条管线铁律

- **Manifest 接缝契约**：网格/贴图旁固定产出 JSON 清单，记录单位比例、坐标系、VAT `bound_min/max`、法线 `Y+/Y-` 手性、ComfyUI `seed` 与源工程版本。
- **Blender 免 `bpy.ops` 且正确报错**：批处理一律用 `bpy.data` / `bmesh` / `depsgraph`；配合 `blender -b --factory-startup --python-exit-code 1 -P script.py`，失败直接 `raise` 未捕获异常（把 `SystemExit` 转为 `RuntimeError`），不要吞异常后 `sys.exit(1)`。
- **Houdini 运算下沉 VEX**：大规模顶点操作放进 VEX 或原生 SOP，Python 只做参数调度与 ROP 驱动。
- **ComfyUI 区分 UI 与 API JSON**：脚本只驱动 `.api.json`，通过 `_meta.title` 语义标题定位节点并锁定 `seed`，绝不硬编码易变的数字键。
- **Git + Git LFS 三分法**：纯文本进 Git，源二进制（`.uasset`、`.blend`、`.hip*`、`.fbx`、`.glb`、`.exr`）走 LFS 且不可合并文件建议 `lockable`，大模型权重与备份文件（`.safetensors`、`*.blend1`、`backup/`）一律进 `.gitignore`；拆单时严禁并发改写同一 LFS 二进制。

## Common questions

**为什么 Blender Python 脚本里写 `sys.exit(1)` 还是会让 CI 显示成功？**

因为 Blender 内嵌 Python 解释器在部分上下文会拦截或改变退出路径；稳定返回非零退出码的组合是命令行加 `--python-exit-code 1`，并在脚本里让异常直接未捕获抛出（如果底层库触发了 `SystemExit`，先捕获并转为 `RuntimeError` 再抛出）。

**为什么 ComfyUI 不能直接提交画布导出的普通 JSON？**

普通 `.ui.json` 混杂了节点坐标、折叠状态和前端排版数据，`/prompt` API 接口根本不认；脚本必须驱动导出的 API 格式 `.api.json`，并且按 `_meta.title` 查找节点，避免以后调整连线重新编号时改错参数。

**引擎侧和 DCC 侧分别怎么选文件格式？**

进 Godot 4 优先用 glTF 2.0 (`.glb`)，原生契合米制右手系 Y-Up；进 UE5 优先用规范化 FBX / USD（左手系 Z-Up 厘米制，法线绿通道 Y- DirectX）。所有 `Apply Scale (1,1,1)`、轴心归底和法线手性翻转都在导出落盘前一次归正。

## It's working if

- 每个导出资产旁都有对应的 `<asset_name>.manifest.json`，引擎导入脚本只读取该清单完成材质组装，没有靠正则猜后缀的脆弱逻辑。
- Blender 脚本里没有遍历调用 `bpy.ops` 的 UI 上下文依赖，在无头 `--factory-startup --python-exit-code 1` 模式下出错必返回非零退出码。
- 多人/多分支协作时，`.gitattributes` 已把源二进制纳入 LFS，`.gitignore` 已拦住大模型权重与备份目录，也没有两个并发任务单同时写同一个 `.blend` / `.hda`。
- 复杂导出脚本和 VEX Wrangle 顶部附有按 [visual-code-comments](./visual-code-comments.md) 规范编写的单位/手性/失败分支流图注释。

## Where it fits

**角色**：跨软件资产管线核心纪律（Model-invoked Reference）。

**相邻技能**：与 [asset-validation](./asset-validation.md)（入库与导出门禁）、[visual-feedback](./visual-feedback.md)（贴图错位平铺图与多视角几何自检）、[to-tickets](./to-tickets.md) / [implement-spec](./implement-spec.md)（LFS 二进制任务单串行化）紧密协作。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/dcc-comfy-pipeline/SKILL.md)。
