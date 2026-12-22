## What it does

不再重复采访提问，直接将当前会话已敲定的技术美术方案合成为包含目标渲染环境、GPU/变体预算、美术师用户故事、实现决策以及验证接缝（自动化校验 + Lookdev Gym）的结构化规格书，并发布到任务追踪器。

## When to reach for it

仅限用户手动输入 `/to-spec` 触发，适合在 `/grill-with-docs` 或 `/wayfinder` 收敛完成后调用。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

主干流承上启下的合成节点：承接 `grill-with-docs`，下游衔接 `to-tickets` 拆单。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
