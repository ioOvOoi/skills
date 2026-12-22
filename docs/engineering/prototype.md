## What it does

`prototype` 构建**抛弃式快速验证原型**，只为回答一个具体的技术美术设计问题（某个材质/VFX 在引擎里哪种实现手感和帧耗时更好，或某套 DCC 管线/PCG/数据变换规则跑起来对不对）。

它的关键约束是**隔离且抛弃，绝不污染正式生产资产**：原型从第一天起就带有 `_Prototype` / `proto_` 标识、砍掉一切单元测试与工程抽象，拿到答案后把胜出结论正式重写进生产模块，再将原型归档到独立分支 `prototype/<name>` 保持主干干净。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/prototype`，也会在你需要进引擎对比视觉变体或快速试跑管线逻辑时自动启用。

| 你想回答的问题 | 走哪条分支 | 参考规范 |
| --- | --- | --- |
| “这个 Shader / 材质 / 后处理 / VFX 长什么样、哪套方案 GPU 耗时更低？” | **Lookdev 视觉分支**：独立校准关（Lookdev Gym）同屏切换变体与耗时对比 | [LOOKDEV.md](../../skills/engineering/prototype/LOOKDEV.md) |
| “这套资产管线规则 / 程序化算法 / 状态变换逻辑对不对？” | **Pipeline Logic 分支**：剥离编辑器 GUI 的无头脚本或单文件 HTML 预览器 | [PIPELINE-LOGIC.md](../../skills/engineering/prototype/PIPELINE-LOGIC.md) |
| 还在用文字就能聊清楚的架构与需求取舍 | 先别写原型，用 [grill-with-docs](./grill-with-docs.md) | - |
| 方案已经拍板，要写正式生产代码与测试 | 直接走 [implement](./implement.md) 与 [tdd](./tdd.md) | - |

## 六条铁律与“一手参考档案”

所有原型都必须遵循：第一天就命名隔离（UE 放 `/Game/_Prototype/<Topic>/` 用 `Proto_`，Godot 放 `res://_prototype/<topic>/` 用 `proto_`）；一键秒开运行；默认只写内存或系统临时目录（`$env:TEMP` / `/tmp` / `PROTOTYPE_WIPE_ME`），严禁覆写正式 `.uasset` / `.tres` / `.fbx`；砍掉一切工程包装；把变体名、关键参数和 GPU/数据开销亮在明面上；结束后提交至独立 `prototype/<name>` 分支留作**一手参考档案（Primary Source）**。

## Common questions

**既然叫“抛弃式原型”，为什么最后还要留一个 `prototype/<name>` 分支而不是直接删掉？**

所谓“抛弃”是指绝不把它合并进 `main`/`dev` 当生产代码用。保留在独立分支并在任务单留下分支指针，可以让后续写正式母材质或插件的人随时翻阅当初真实跑出答案的原始参数和代码（比口头转述更可靠）。

**应该在正式开发前把整个管线或所有材质都原型化一遍吗？**

不应该。原型只用来回答**嘴上聊不清楚的“不可拷问问题”**（比如水面掠射角高光手感、某种减面算法对锐利硬边的保留效果）。已经能用文字拍板的常规工程直接进主流程，避免把原型做成第二套半成品。

**跨目录做隔离原型怎么带走当前拷问上下文？**

不要一边开原型一边把原来的长对话填爆：先用 [handoff](../productivity/handoff.md) 写一份精简交接单，在新会话/新目录里加载它跑 `/prototype`，拿到结论后再带回主线。

## It's working if

- 原型文件全部分散在 `_Prototype/`、`_prototype/` 或 `proto_*` 前缀下，没有任何正式母材质、正式关卡或源二进制被改动。
- Lookdev 原型打开就能同屏切换不同方案并直观看到变体名与 GPU 耗时/指令数对比；管线逻辑原型一条命令或双击 HTML 即可跑出输入输出变化。
- 原型目录里没有单元测试、过度抽象接口或复杂错误兜底。
- 拿到结论后主干保持干净，原型沉淀在 `prototype/<name>` 分支且对应任务单记录了该分支指针。

## Where it fits

**角色**：标准生产流里的可选支线，也可随时独立调用（Standalone）。

**相邻技能**：常在 [grill-with-docs](./grill-with-docs.md) 或 [grill-me](../productivity/grill-me.md) 遇到“必须看一眼才答得出来”的问题时切出，配合 [handoff](../productivity/handoff.md) 往返，Lookdev 分支会用到 [shader-lookdev](./shader-lookdev.md) 与 [visual-feedback](./visual-feedback.md)。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/prototype/SKILL.md)。
