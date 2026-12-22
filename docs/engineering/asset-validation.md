## What it does

`asset-validation` 负责把游戏团队里反复口头强调的美术资产规范（贴图 `sRGB` 开关、ORM 通道、命名与路径、UV/LOD/碰撞体、ComfyUI PBR 合规、Git LFS 防爆仓）固化成能自动变红的校验规则与门禁。

它的核心约束是**双端同源与默认只读**：同一套纯校验内核既在编辑器按钮里跑，也在无头 CLI 与 CI 里跑；默认扫描绝不静默修改资产文件，只有显式传入 `--fix` 且属于 100% 无损确定性的机械错误时才允许自动修复。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/asset-validation`，也会在设计资产规范检查、导出前自检、贴图/LOD/UV 校验或防止非 LFS 大文件入库时自动启用。

| 需求 | 选用技能 |
| --- | --- |
| 编写/扩展 UE5、Godot 4、DCC 或 Git LFS 校验规则与 pre-commit 门禁 | `asset-validation` |
| 给纯数据转换或几何工具脚本写红绿行为单元测试 | [tdd](./tdd.md) |
| 设计跨软件导出清单（Manifest）与无头 `hython` / `bpy` 脚本 | [dcc-comfy-pipeline](./dcc-comfy-pipeline.md) |
| 查清某个已入库资产为什么导入报错或 Cook 失败 | [diagnosing-bugs](./diagnosing-bugs.md) |

## Prerequisites

- 需要知道目标引擎与无头 CLI 入口（建议先由 `/setup-ta-skills` 写入 `docs/agents/ta-stack.md`）。
- 引擎侧无头实现参考见 [VALIDATORS-REF.md](../../skills/engineering/asset-validation/VALIDATORS-REF.md)。

## 合格规则的四条底线

- **自带修复动作**：报错必须写明资产路径、规则 ID、后果以及怎么修（如“取消勾选 sRGB 并设为 Masks”），不能只吐一句“校验失败”。
- **按范围快扫**：支持单资产、指定目录或仅扫描 Git Staged / Perforce Changelist，不强迫小改动扫完整座 100GB 工程。
- **Error 与 Warning 分层**：必出 Bug 或崩库的标红灯阻断；特写武器 4K 贴图等软预算标黄灯，并支持显式豁免白名单，避免“狼来了效应”。
- **尽量左移到 DCC 导出前**：未冻结缩放、轴心漂移、法线翻转和单位错位尽量在 Blender/Houdini 导出瞬间拦截。

## Common questions

**应该一次性把七大校验切面全加上吗？**

不要。只固化项目里已经口头强调过两次以上、真实踩过坑的规则。凭空堆砌几十条没人认同的教条只会逼美术师天天绕开预提交钩子或加 `--no-verify`。

**主美特写道具必须破例用 4K 贴图，会被 CI 永远卡死吗？**

不会，只要把软预算归为 `Warning` 并接入显式豁免清单（例如 `ta-validation-waivers.json` 或 Asset Metadata Tag）。只有法线误开 `sRGB`、断链引用、非法中文路径和大模型权重误入 Git 这类硬错误才无条件阻断。

**`--fix` 能自动修骨骼权重或 UV 重叠吗？**

绝对不能。自动修复只适用于结果 100% 确定且无损语义的机械问题（例如把 `*_ORM` 关闭 `sRGB` 并设压缩格式为 Masks）。涉及美术造型或布局的修改必须交回人或 DCC 处理。

## It's working if

- 每条红灯报错同时包含规则编号、资产路径、失败原因和一步到位的修复动作，美术师无需截图追问就能自行修好。
- 校验内核不依赖任何弹窗 UI，同一命令在本地编辑器和无头 CI 下给出完全一致的退出码和报告。
- 只针对单个修改目录或 staged 文件运行时，能在数秒内返回结果。
- pre-commit 钩子能真实拦住未匹配 LFS 的大二进制文件及 `.safetensors` / `*.blend1` 等禁止入库产物。

## Where it fits

**角色**：底层专业纪律与自动化门禁（Model-invoked Reference）。

**相邻技能**：常与 [dcc-comfy-pipeline](./dcc-comfy-pipeline.md)（导出端左移拦截）、[tdd](./tdd.md)（给校验器本身写先红后绿测试）配合，在 [implement](./implement.md) 交付前执行，也常在 [retro](./retro.md) 复盘后把反复踩坑的新规则固化进来。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/asset-validation/SKILL.md)。
