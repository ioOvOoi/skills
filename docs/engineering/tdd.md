## What it does

`tdd` 面向技术美术中的**确定性可测模块**（DCC 导入导出、资产校验器、程序化几何计算、插件纯数据内核、Manifest 解析）执行垂直切片的“先红后绿”测试驱动循环。

它的两条核心约束是：**只在预先确认的公共接口接缝处写测试**，以及**明确拒绝为纯粹的主观视觉审美硬写同义反复的假单元测试**（水面高光“好不好看”走 Lookdev Gym，不走 `expect()`）。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/tdd`，也会在需要为工具管线、校验器、算法或引擎模块先写测试（red-green）时自动启用。

| 当前对象 | 选用技能 |
| --- | --- |
| 有清晰输入输出契约的确定性代码（变换、校验、解析、状态机） | `tdd` |
| 资产本身是否符合 naming / sRGB / LOD / LFS 规范 | [asset-validation](./asset-validation.md) |
| 着色器手感、材质光影与画面审美验证 | [shader-lookdev](./shader-lookdev.md) + [visual-feedback](./visual-feedback.md) |
| 还没敲定公共接口该长什么样 | 先用 [codebase-design](./codebase-design.md) 或 [to-spec](./to-spec.md) 钉死接缝 |

## Prerequisites

- 依赖 [codebase-design](./codebase-design.md) 提供的深模块与接缝词汇。
- 随技能附带测试写法与 Mock 边界参考：[tests.md](../../skills/engineering/tdd/tests.md) 与 [mocking.md](../../skills/engineering/tdd/mocking.md)。

## 拒绝三种废测试

1. **绑定内部实现**：一改私有函数名就挂掉，或者疯狂 mock 内部协作者、断言调用次数而非公共结果。
2. **同义反复（Tautological）**：用被测代码同样的公式算出“预期值”，测试永远自证通过；预期值必须来自外部真值（已知样例、规格书数值、手算边界）。
3. **水平切片批量写**：一口气把所有测试全写完再写实现，容易测成脑补结构；正确节奏是写一个红测试 -> 最少代码变绿 -> 再切下一个垂直行为切片。

## Common questions

**为什么只有“红 -> 绿”，没有传统的“Refactor 重构”阶段？**

上游移除了独立 Refactor 阶段，因为实践里 Agent 很少在实现途中克制地做小步重构，而且把重构与审查剥离到独立上下文的 [code-review](./code-review.md) 里执行效果明显更稳。

**如果一个改动只是胶水配置或单行导出映射，也必须走 `tdd` 吗？**

不需要。没有独立真值可断言的纯胶水代码强跑 `tdd` 只会写出复述实现的同义反复测试。先判断改动是否包含可失败的真实行为契约，再决定是否进红绿循环。

**DCC 插件逻辑绑死在编辑器 UI 按钮里没法写测试怎么办？**

这正是接缝划错了的信号：按 [codebase-design](./codebase-design.md) 把纯数据与规则判断抽离为无头核心模块，让按钮只做薄适配器，再在无头核心的公共入口写红绿测试。

## It's working if

- 在写第一行测试前，Agent 先列出了准备测试的公共接口接缝并等你确认（或直接沿用规格书已拍板的接缝）。
- 每次只新增一个能真实失败的垂直切片测试，用最少代码使其变绿，没有先写满一整页“想象中的测试”。
- 预期值来源于独立手算结果或样例输入，且面对 Shader 视觉美学时没有硬造脆弱的假断言。

## Where it fits

**角色**：底层验证纪律（Model-invoked Reference）。

**相邻技能**：依赖 [codebase-design](./codebase-design.md) 定义接缝，由 [implement](./implement.md) 与 [implement-spec](./implement-spec.md) 按任务单驱动运行，重构环节留给 [code-review](./code-review.md)。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/tdd/SKILL.md)。
