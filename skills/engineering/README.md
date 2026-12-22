# Engineering (技术美术工程技能)

日常用于 UE5、Godot 4、Shader 研发、DCC 资产管线与编辑器工具链的核心工程技能。

## User-invoked（用户主动调用）

仅在你显式输入命令时运行（Claude Code: `disable-model-invocation: true`; Codex: `agents/openai.yaml` 中 `policy.allow_implicit_invocation: false`）。

- **[ask-ta](./ask-ta/SKILL.md)**: 询问当前技术美术场景该用哪个技能或工作流路由。
- **[setup-ta-skills](./setup-ta-skills/SKILL.md)**: 初始化游戏/TA 仓库配置（引擎栈、二进制资产红线、任务追踪器、分诊标签与领域文档）。每个仓库运行一次。
- **[grill-with-docs](./grill-with-docs/SKILL.md)**: 深度拷问技术美术方案（渲染路径、帧预算、美术参数与边缘情况），同步维护 `GLOSSARY.md` 与 `docs/adr/`。
- **[wayfinder](./wayfinder/SKILL.md)**: 为超出单次会话容量的大型技术美术开荒工程建立共享决策地图，逐单拨开迷雾。
- **[to-spec](./to-spec/SKILL.md)**: 将已讨论清楚的方案合成为含引擎约束、性能预算与验收接缝的技术美术规格书并发布到追踪器。
- **[to-tickets](./to-tickets/SKILL.md)**: 将规格书或计划拆解为带阻塞依赖边的端到端“曳光弹”垂直切片任务单（含大规模资产 Expand-Contract 迁移策略）。
- **[implement](./implement/SKILL.md)**: 按规格书或单张任务单执行开发，遵守二进制资产保护红线，驱动校验并在提交后运行 `/code-review`。
- **[implement-spec](./implement-spec/SKILL.md)**: 在单条集成分支上按任务图并发推进整份规格书（内置二进制资产与共享场景互斥保护），收尾统一审查。
- **[improve-codebase-architecture](./improve-codebase-architecture/SKILL.md)**: 扫描 Shader 库、母材质分层与工具链中的浅模块和耦合泄漏，生成可视化 HTML 诊断报告并拷问深化。
- **[triage](./triage/SKILL.md)**: 驱动美术报障、渲染问题与工具需求穿过分诊状态机并生成 Agent Brief。
- **[retro](./retro/SKILL.md)**: 会话后环境复盘，把踩过的坑沉淀为自动化资产门禁、Shader 检查、编码规范或导航指针。

## Model-invoked（模型自动 / 手动皆可调用）

模型可根据任务上下文自动触发，也可由用户直接输入调用。

- **[shader-lookdev](./shader-lookdev/SKILL.md)**: UE5 (HLSL / `.ush` / Material Graph) 与 Godot 4 (`.gdshader` / `.gdshaderinc`) 着色器开发、美术窄接口设计与 GPU 性能优化纪律。
- **[dcc-comfy-pipeline](./dcc-comfy-pipeline/SKILL.md)**: Houdini (`hython` / VEX / HDA / VAT)、Blender (`blender -b` / `bpy.data` / glTF & FBX)、ComfyUI（API 工作流自动化与 PBR 无缝去光影贴图合成）及 Git + Git LFS 二进制管线规范。
- **[visual-code-comments](./visual-code-comments/SKILL.md)**: 以技术美术“节点连线图”思维在 Shader、VEX 与管线代码中嵌入永不歪框的左脊柱流程图注释（标注空间转换、值域与通道拆包），也可直接调用给晦涩代码无损加装导航流程图。
- **[visual-feedback](./visual-feedback/SKILL.md)**: 多模态视觉反馈与 MCP 实时编辑器验证闭环（UE 5.8+ Unreal MCP、Godot MCP、Blender MCP 及无头 2x2 四宫格抓图自检，终结 AI 盲写 Shader 与模型脚本）。
- **[asset-validation](./asset-validation/SKILL.md)**: 构建与运行涵盖 UE5、Godot 4、Blender/Houdini 导出前自检、ComfyUI PBR 贴图质量与 Git LFS 防爆仓门禁的自动化校验器。
- **[prototype](./prototype/SKILL.md)**: 构建抛弃式快速验证原型：支持 Lookdev 视觉测试场多变体对比（`LOOKDEV.md`）与剥离 UI 的管线逻辑验证（`PIPELINE-LOGIC.md`）。
- **[diagnosing-bugs](./diagnosing-bugs/SKILL.md)**: 渲染伪影、掉帧卡顿与打包崩溃的六阶段紧反馈诊断闭环。
- **[tdd](./tdd/SKILL.md)**: 面向管线工具、校验器与确定性逻辑的红绿垂直切片测试闭环（明确区分自动化接缝与主观视觉验收）。
- **[codebase-design](./codebase-design/SKILL.md)**: 设计深模块（Deep Modules）的统一架构词汇与原则（窄美术接口深实现、无头管线核心与编辑器 UI 解耦、Design-It-Twice）。
- **[domain-modeling](./domain-modeling/SKILL.md)**: 主动消除跨工种术语歧义，实时维护 `GLOSSARY.md` 与高逆转成本管线 `ADR`。
- **[code-review](./code-review/SKILL.md)**: 基于基准点的双轴并行审查：**Standards**（项目规范 + TA 坏味道基线）与 **Spec**（规格完整度与性能预算核对）。
- **[pr](./pr/SKILL.md)**: 技术美术 PR / MR 描述模板：直观管线/数据流图 + 视口/Profiler 前后对比硬证据 + 二进制/UID 单向门风险评估。
- **[research](./research/SKILL.md)**: 派发后台子智能体针对引擎源码、官方文档与图形学一手资料做调研并在仓库沉淀带引用报告。
- **[wizard](./wizard/SKILL.md)**: 生成交互式终端向导脚本，引导人工完成引擎绑定、密钥配置或无 API 的编辑器手动步骤。
