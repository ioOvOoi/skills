## What it does

`retro` 对刚结束的技术美术或工具开发会话做**环境复盘**：回顾本次真实发生的返工、报错和弯路，把值得长期预防的问题沉淀为自动化检查（资产校验/Shader 编译门禁）、审阅规范（`CODING_STANDARDS.md`）或极简导航指针。

它的关键约束是**只基于本次会话的真实记录改进“环境”，绝不凭空编造通用最佳实践，也反对把所有教训都往 `AGENTS.md`/`CLAUDE.md` 里硬塞**。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/retro` 触发，平时零上下文占用。

- 刚打完一场硬仗（排查了半天某类导入崩溃、反复返工了某种材质写法），准备 `/clear` 之前跑一次。
- 如果会话本身极其丝滑、没有任何踩坑，可以跳过 `retro`，不必硬凑规则。
- 若会话已经太长进入钝化区间，先 `/clear`，再把新开的 `/retro` 指向刚才那次会话的日志记录。

## Prerequisites

- 复盘提议修改指引文件或创建规则前，会主动加载 [writing-for-agents](../productivity/writing-for-agents.md) 来约束行文长度和删除无效废话。

## 机械检查 > 规范文档 > `AGENTS.md`

`retro` 最重要的分流原则是：凡是能写脚本自动变红的机械错误（如法线误开 `sRGB`、漏配 LFS），一律建议固化为自动化检查（例如 [asset-validation](./asset-validation.md) 或 CI 门禁）；需要人工/审阅裁量的判断类规则放进 `CODING_STANDARDS.md` 供 [code-review](./code-review.md) 读取；只有“去哪里找什么”的极简导航指针才进 `AGENTS.md` / `CLAUDE.md`。

## Common questions

**Agent 老犯同一个错，为什么不直接往 `CLAUDE.md` 加一行“记住不要再犯”？**

因为 `CLAUDE.md` 会无条件加载进每一次会话，每多塞一句就会稀释其他规则的权重，还会随代码演进过期。`retro` 也不是记忆系统：它不负责记流水账，而是改造成“下次想犯错会被自动拦住”的环境。

**`retro` 会不会把 CI 和 lint 越堆越臃肿，永远只增不减？**

确实需要人兜底。它读完当前会话后能标出指引文件里的冗余废话并建议删除，但它看不到上个月加的某条 lint 如今是不是天天误报。任何一条新检查上线前都该先试跑核验，长期频繁误报的规则由人主动剪掉。

**如果仓库压根没有 `CODING_STANDARDS.md`，它说的规范写到哪？**

首次出现需要由审阅者判断的长期规则时，`retro` 会提议新建 `CODING_STANDARDS.md`。你确认创建后，后续 [code-review](./code-review.md) 的 Standards 轴会自动读取它。

## It's working if

- 每一条建议都能指回本次会话里真实卡壳的某一刻，没有泛泛而谈的“加强测试覆盖”。
- 若仓库里已有现成检查只是没接上流水线，它的建议是“接通它”，而不是重复造第二套脚本。
- 长期跑下来，机械错误变成了会失败的自动化检查，而 `AGENTS.md` / `CLAUDE.md` 反而变得更短更准。

## Where it fits

**角色**：标准生产流末尾的收尾步骤（`grill-with-docs -> to-spec -> to-tickets -> implement -> code-review -> retro`）。

**相邻技能**：经常向 [code-review](./code-review.md) 的规范文件与 [asset-validation](./asset-validation.md) 的门禁规则输血，动笔前加载 [writing-for-agents](../productivity/writing-for-agents.md)；与巡检代码结构本身的 [improve-codebase-architecture](./improve-codebase-architecture.md) 互为镜像。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/retro/SKILL.md)。
