## What it does

`research` 派发独立的后台阅读调研，针对一手高可信资料（Epic/Godot 引擎源码与官方文档、图形 API 规范、SIGGRAPH/GDC 资料、Houdini/Blender 官方 API）彻底查清一个技术问题，并在仓库内沉淀一份带精确出处链接或源码行号的 Markdown 报告。

它的关键约束是**只认一手信源（Primary Sources），且把大量翻文档的苦力活委派给新上下文**：避免把几万字网页和源码塞爆你当前正在设计的对话窗口，同时拒绝把二次博客转载当成既定事实。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/research`，也会在需要查清引擎机制、渲染原理、API 细节或委派后台阅读任务时自动启用。

| 需求 | 选用技能 |
| --- | --- |
| 需要查证引擎源码/官方文档/论文，产出带引用的调研报告 | `research` |
| 需要进引擎试跑画面手感或验证某算法效果 | [prototype](./prototype.md) |
| 希望通过多会话互动学习掌握某门图形学知识并保留学习记录 | [teach](../productivity/teach.md) |

## Common questions

**什么才算“高可信一手信源”？**

引擎真实源码（如本地引擎仓或官方 GitHub）、官方 API 文档与发行说明、Khronos/DirectX/Vulkan 规范、SIGGRAPH/GDC 原作者讲义和论文。社区帖子或 AI 总结只能当检索线索，不能作为最终结论的唯一依据。

**调研报告应该放哪、要不要提交进 Git？**

如果结论支撑长期架构或后续多个任务（如引擎渲染路径边界、ComfyUI API 规范），存进仓库调研目录（如 `docs/research/`）并随分支提交；如果是临时一次性的查证，放到 `.scratch/` 或不入库目录即可。

**它跟 `/wayfinder` 里的调研决策单是什么关系？**

当 [wayfinder](./wayfinder.md) 拆出 `research` 类型决策单时，你可以直接开独立后台会话调用 `research` 把它啃完，结论写回决策单后即可解锁被阻塞的拷问单。

## It's working if

- 每条关键结论旁边都附有真实核对过的源码路径、行号、版本或官方文档 URL，而不是模糊的“通常来说”。
- 调研过程明确区分了“源码/文档明文证实”、“基于实测的推断”和“当前版本未验证”。
- 读完大量资料的中间噪音留在子智能体窗口里，回到主会话的是一份精炼可复用的 Markdown 报告。

## Where it fits

**角色**：随时可调用的独立后台调研工具（Standalone），也常作为标准生产流第 0 步与 [wayfinder](./wayfinder.md) 的前置调查手段。

**相邻技能**：与 [prototype](./prototype.md)（跑实验验证）和 [teach](../productivity/teach.md)（系统教学留存）形成互补；调研结论常被 [grill-with-docs](./grill-with-docs.md) 和 [to-spec](./to-spec.md) 引用。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/research/SKILL.md)。
