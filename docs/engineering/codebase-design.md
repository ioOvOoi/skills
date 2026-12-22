## What it does

`codebase-design` 提供一套设计**深模块（Deep Module）**的统一架构词汇：窄接口、深实现、接缝（Seam）、适配器、杠杆率与局部性，用来设计母材质/Shader Include 分层、编辑器插件与无头 DCC 管线核心。

它的关键约束是**只做词汇与原则参考，不是可独立跑完的流程驱动器**：它规定模块该长什么样，但不自带问答节拍或检查点，通常需要被 [grill-with-docs](./grill-with-docs.md)、[improve-codebase-architecture](./improve-codebase-architecture.md) 或 [tdd](./tdd.md) 调用驱动。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/codebase-design`，也会在讨论母材质分层、管线核心与编辑器 UI 解耦、接缝边界或“Design It Twice”多方案推演时自动启用。

| 当前目标 | 选用技能 |
| --- | --- |
| 扫描现有仓库哪里模块太浅、需要深化并出 HTML 报告 | [improve-codebase-architecture](./improve-codebase-architecture.md) |
| 设计新模块前把需求和边界问透 | [grill-with-docs](./grill-with-docs.md) |
| 在选定公共接缝处先红后绿写测试 | [tdd](./tdd.md) |
| 查阅深模块判定准则或并行推演多套接口方案 | `codebase-design`（附 [DEEPENING.md](../../skills/engineering/codebase-design/DEEPENING.md) 与 [DESIGN-IT-TWICE.md](../../skills/engineering/codebase-design/DESIGN-IT-TWICE.md)） |

## Prerequisites

无额外仓库配置依赖。附带两份按需读取的参考：[DEEPENING.md](../../skills/engineering/codebase-design/DEEPENING.md) 与 [DESIGN-IT-TWICE.md](../../skills/engineering/codebase-design/DESIGN-IT-TWICE.md)。

## 深模块在 TA 里的形状

把 300 行资产校验或导出逻辑直接写进 `EditorUtilityWidget` 或 Godot `EditorPlugin` 按钮回调里，是典型的“浅模块/UI 耦合”；把几十个底层数学乘数裸露为母材质参数，是典型的“接口泄漏”。深化后的形状是：底部保留极薄的编辑器 UI 适配器，内部收拢为可无头测试的纯数据核心；母材质对外只暴露窄的美术语义接口。

## Common questions

**为什么直接开新会话喊一句 `/codebase-design` 容易烧掉大量 Token 且一直不提问？**

因为它是参考手册而不是带停顿检查点的流程技能。单独把它当任务丢给新会话时，Agent 往往会抓取里面最像流程的 `DESIGN-IT-TWICE.md`，径自派发子智能体反复扫仓库。正确做法是用 [grill-with-docs](./grill-with-docs.md) 或 [improve-codebase-architecture](./improve-codebase-architecture.md) 做驱动，让它们把 `codebase-design` 当词表消费。

**深模块是不是等同于某套文件夹目录规范（比如必须按某树形拆目录）？**

不是。模块深度衡量的是“接口有多窄、隐藏的复杂度有多深”，与文件系统怎么摆文件夹相互独立。即使文件夹分得很细，只要调用方仍须穿过三层转发才能调通一个导出步骤，它依然是浅模块。

**怎么防止后续代码绕开模块接口直接引用内部实现？**

单靠概念约束拦不住随手 import。工程里必须结合机制守卫：如引擎/插件的包导出边界、依赖检查脚本或 [asset-validation](./asset-validation.md) / CI 门禁，必要时把接口纪律记入项目 `CODING_STANDARDS.md` 供 [code-review](./code-review.md) 核查。

## It's working if

- 设计讨论围绕“暴露了哪些最少概念、隐藏了哪些变化细节、无头核与 UI 如何划接缝”展开，而不是只堆目录结构图。
- 关键母材质或管线接口能对比出至少两种明显不同的设计形状（Design It Twice），并说清各自隐藏的复杂度。
- 下游 [tdd](./tdd.md) 可以直接在这个公共接口上写测试，无需 mock 一堆内部私有步骤。

## Where it fits

**角色**：共享架构词汇层（Model-invoked Reference）。

**相邻技能**：与 [domain-modeling](./domain-modeling.md) 共同构成全套技能的底层词汇层（后者管业务/项目领域名词，本技能管模块形状）；直接服务于 [tdd](./tdd.md)、[improve-codebase-architecture](./improve-codebase-architecture.md)、[shader-lookdev](./shader-lookdev.md) 与 [dcc-comfy-pipeline](./dcc-comfy-pipeline.md)。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/codebase-design/SKILL.md)。
