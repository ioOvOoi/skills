## What it does

扫描近期高频变动的 Shader 库、母材质分层与工具代码中的浅模块和职责泄漏（如绑死在编辑器按钮回调里的批处理逻辑），在临时目录生成带前后对比图的可视化 HTML 报告，并针对选定项拷问深化方案。

## When to reach for it

仅限用户手动输入 `/improve-codebase-architecture` 触发，适合定期架构体检。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

日常维护入口，选定深化目标并经 `grilling` + `domain-modeling` 厘清后即可汇入 `to-spec` / `implement` 主干流。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
