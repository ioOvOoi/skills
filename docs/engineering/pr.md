## What it does

`pr` 规定技术美术 PR / MR 描述正文的结构：先给一张一眼看清改动的最小直观结构图（**Summary**），再摆出改动前后硬证据（**Evidence**），最后明确判断这次合并是单向门还是双向门以及爆炸半径（**Merge Danger**）。

它只是**正文格式规范，不是提交或建 PR 的工作流**：它不会替你 push 分支、开 PR 或决定哪些改动该拆出去；当你要求撰写 PR/MR 正文时，它直接约束输出形状。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/pr`，也会在撰写 PR / MR 描述正文时自动触发。

- 分支已经通过 [code-review](./code-review.md) 并准备交给人审阅时使用。
- 还没审完 diff 就先别急着写 PR，先跑 [code-review](./code-review.md)。

## 三段式正文与“门型判定”

- **Summary**：优先选**最小的直观视图**（伪代码、调用树、文件树、Mermaid 图或精简 diff），辅以极短文字，绝不用长篇大论复述 diff。
- **Evidence**：改动前后对比。视觉/材质/几何改动优先放视口截图、2x2 四宫格或 RenderDoc / Profiler 对比图；纯管线改动放“改前红 -> 改后绿”的最小命令输出或断言。
- **Merge Danger**：显式标明是**双向门（低成本回滚）**还是**单向门（难逆转）**，并列出爆炸半径（如批量重存二进制 `.uasset`、破坏 Redirector、改动 Godot `uid://` 或打包变体基线）。

## Common questions

**Agent 自己标的“双向门、爆炸半径小”能直接信任吗？**

不能盲信。写代码的人自己给自己打风险分天然偏乐观，尤其是 diff 里看不出不可逆副作用时（比如批量重存二进制资产或对外导出清单格式变更）。审阅时最该细看的一行就是 Merge Danger，最好事先把团队视为单向门的改动清单写进项目规范。

**它会替我把 PR 直接发到 GitHub/GitLab 吗？**

不会，`pr` 只负责正文模板（[implement-spec](./implement-spec.md) 会在 PR 工作流里自动创建 Draft PR 并复用本模板）。你显式要求建 PR 时，宿主再调用 `gh`/`glab` 填入该正文。

**我的仓库已经有自己的 PR 模板了，怎么共存？**

项目自带的 PR 模板优先保留其必填字段（如关联单号、测试勾选），把 Summary 最小图、Evidence 前后证据和 Merge Danger 门型判定填进对应段落即可。

## It's working if

- 正文开头没有客套废话，上来就是一张抓重点的小图配几行说明，而不是把整份 diff 翻译成文字墙。
- 涉及视觉或性能的改动带有真实前后对比证据（截图 / Profiler / 命令行输出），纯工具改动带有红转绿证据。
- Merge Danger 一栏点明了是否涉及二进制重存、Redirector、UID 或对外契约变化，以及具体的爆炸半径。

## Where it fits

**角色**：收尾交付格式规范（Model-invoked Reference）。

**相邻技能**：通常紧接 [code-review](./code-review.md) 与 [visual-feedback](./visual-feedback.md) 之后使用，也会被 [implement-spec](./implement-spec.md) 在更新 Draft PR 时调用。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/pr/SKILL.md)。
