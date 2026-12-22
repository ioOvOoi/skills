## What it does

在单条集成分支上按任务依赖图并发调度全新窗口的子智能体完成整份规格书；内置游戏工程并发护栏，仅对纯文本隔离模块开启独立 Worktree 并发，对二进制 `.uasset` 或共享大场景严格串行合入。

## When to reach for it

仅限用户手动输入 `/implement-spec` 触发，适合多模块插件、Shader 库或 DCC 工具链的整包推进。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

替代逐单手动跑 `implement` 的编排模式，全图合入后统一运行一次 `code-review`。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
