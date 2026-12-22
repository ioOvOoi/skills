# 技能触发与路由机制 (Skill Mechanics)

[`writing-for-agents`](SKILL.md) 的技能专项补充：规定 `SKILL.md` frontmatter、调用权限切分与路由技能约束。

## 两种调用模式

- **Model-invoked（模型自动 / 手动皆可）**：省略 `disable-model-invocation`（且 `agents/openai.yaml` 不带 `policy` 块）。`description` 面向模型编写，清晰列出触发场景分支，常驻在技能选择器上下文中；同时其他技能也可以通过 Skill 工具调用它来复用共享专业纪律（如 `shader-lookdev`、`codebase-design`、`grilling`）。
- **User-invoked（仅限用户手动输入 `/名称`）**：在 `SKILL.md` 设置 `disable-model-invocation: true`，并在 `agents/openai.yaml` 同步设置 `policy.allow_implicit_invocation: false`。零常驻上下文开销，其他任何技能都无法调用它，只能由人类亲自敲命令触发；`description` 面向人类写一句清爽的功能简介即可。

## 路由器技能（Router Skill）

当用户主动调用的编排技能超过五六个时，靠人脑死记硬背会造成认知负担。解法是提供一个统一的路由器技能（本仓库中的 `/ask-ta`）：人类只需记住 `/ask-ta` 一个入口，描述当前处境，路由器就会读取对应 `SKILL.md` 并指明最顺滑的技能组合路径。
