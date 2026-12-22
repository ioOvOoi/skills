## What it does

技术美术全流程工作流路由器：当你拿不准该调用哪个技能、如何衔接原型与规格书、或在阶段交界处如何管理上下文窗口时，直接向它描述当前处境。

## When to reach for it

仅限用户手动输入 `/ask-ta` 触发，平时零上下文占用。它在推荐或解释任何技能前都会先核对对应 `SKILL.md` 真值。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

作为全套技能的总地图节点，串联 `grill-with-docs -> prototype -> to-spec -> to-tickets -> implement -> code-review -> retro` 主干流以及 `triage`、`diagnosing-bugs`、`wayfinder` 三大入口匝道。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
