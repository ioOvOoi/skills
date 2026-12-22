## What it does

管理外部提来的美术报障、视觉异常与工具需求：双重查重（工程现有功能 + `.out-of-scope/` 历史否决库）、动手复现核实、按需拷问补全边界，并输出不依赖易过期行号的 `Agent Brief`。

## When to reach for it

仅限用户手动输入 `/triage` 触发。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

外部原始问题汇入主干流的入口匝道，产出的 `ready-for-agent` 任务单交由 `implement` 消费。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
