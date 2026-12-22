## What it does

`improve-codebase-architecture` 扫描你的 Shader 库、母材质分层、DCC 脚本与编辑器插件，找出浅模块、耦合泄漏与 UI 绑死逻辑等深化机会，生成一份可交互的 HTML 架构前后对比报告，并在你选定某个候选项后进入拷问设计阶段。

它的关键约束是**只出诊断报告、不擅自改生产代码**：在你看报告并明确拍板选中哪一个候选项、怎么重构之前，仓库里的任何源码都不会被修改。

## When to reach for it

**调用模式**：User-invoked。只能手动输入 `/improve-codebase-architecture` 触发，平时零上下文占用。

- 每隔几天做一次例行架构巡检，或者即将启动大功能前问一句：“怎么改能让接下来的需求好写得多？”
- 母材质开关越堆越多、DCC 脚本每次改个通道要连改五个文件、或批处理逻辑深陷按钮回调里时使用。
- 如果只是审当前一个分支的 diff，改用 [code-review](./code-review.md)；如果是排查具体运行报错，改用 [diagnosing-bugs](./diagnosing-bugs.md)。

## Prerequisites

- HTML 报告模板规范随技能附带于 [HTML-REPORT.md](../../skills/engineering/improve-codebase-architecture/HTML-REPORT.md)。
- 若仓库已有 `GLOSSARY.md` 和 `docs/adr/`，扫描会直接复用项目领域名词，并尊重已经拍板拒绝过的结构决策。

## Common questions

**它会不会永远挑毛病，从来不说“这套代码已经挺好了”？**

确实有这个倾向，因为它的职责就是输出可改进候选项。看报告时请重点盯紧每一张卡片的强度徽章：如果整份报告里的候选全都是弱信号（`Speculative`），那就等于“当前没有值得折腾的重构点”，直接关掉即可。

**我选中一个候选项之后，要立刻在同一个会话里直接动手重构吗？**

不要。当前窗口已经塞满了报告扫描和拷问上下文。正确衔接是：把选中的候选项带着关键结论送进 [to-spec](./to-spec.md)（剩余没选的可以拆成独立任务单），再开干净会话去实现。

**和 [codebase-design](./codebase-design.md) 以及 [retro](./retro.md) 分别有什么区别？**

`codebase-design` 是设计深模块的词表，本技能是拿那套词表去巡检**代码本身**并出报告；而 [retro](./retro.md) 复盘的是**会话过程**，优化的是 Agent 所处的环境（校验规则、规范与导航指针），而不是业务代码结构。

## It's working if

- 报告里的候选项直呼你项目的真实领域概念（如“岩石母材质贴图打包层”“Blender 导出清单模块”），而且命中近期常改的热点区域，不是冷门角落。
- 每张卡片都说清了深化后提升了哪里的局部性/杠杆率、哪些无头测试会变简单，而不是空泛地说“代码更干净”。
- 巡检结束时仓库工作区零代码改动，唯一产出是临时目录下的 HTML 报告；当你因为长期理由拒绝某候选时，它会主动提议记入 ADR 避免下次再报。

## Where it fits

**角色**：定期维护与专项入口匝道（Periodic Maintenance / On-ramp）。

**相邻技能**：底层消费 [codebase-design](./codebase-design.md)、[grilling](../productivity/grilling.md) 与 [domain-modeling](./domain-modeling.md)；产出的选中重构项回流主干 [grill-with-docs](./grill-with-docs.md) 或 [to-spec](./to-spec.md)；与主干末尾的 [retro](./retro.md) 互为镜像。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/improve-codebase-architecture/SKILL.md)。
