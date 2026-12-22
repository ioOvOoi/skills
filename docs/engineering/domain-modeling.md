## What it does

在设计讨论中主动挑战含糊的跨工种黑话（如区分母材质/材质实例、光照烘焙/VAT 烘焙、碰撞简模/HLOD 代理），用极端生产场景做概念压力测试，并实时更新纯概念的 `GLOSSARY.md` 与高逆转成本的 `docs/adr/`。

## When to reach for it

输入 `/domain-modeling` 或在讨论项目术语定义、记录架构决策时自动启用。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

由 `grill-with-docs`、`triage`、`wayfinder` 与 `improve-codebase-architecture` 协同调用。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
