## What it does

围绕单张任务单或小型规格执行闭环开发：遵守 `ta-stack.md` 二进制资产红线，按需拉起 `tdd`、`asset-validation` 与 `shader-lookdev`，运行无头编译/校验反馈，提交后自动触发 `code-review` 并修完审查问题。

## When to reach for it

仅限用户手动输入 `/implement` 触发。多单开发时建议每做完一张单执行 `/clear` 保持窗口锐利。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

主干流的核心执行器，下游直连 `pr` 与 `retro`。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
