## What it does

在开发会话结束后复盘 Agent 的工程环境：优先把刚踩过的机械坑固化为 `asset-validation` 自动校验脚本、编译检查或 linter，把审美裁量补充进 `CODING_STANDARDS.md`，并为 `AGENTS.md` / `CLAUDE.md` 瘦身。

## When to reach for it

仅限用户手动输入 `/retro` 触发，建议在清空会话窗口前执行。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

主干流闭环的最后一棒，让每一次排障都使下一次会话变得更聪明。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
