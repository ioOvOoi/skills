## What it does

面向技术美术确定性模块（DCC 导入导出、资产校验器、程序化几何计算、插件数据内核）的红绿垂直切片测试纪律：只在预先确认的公共接口接缝处写测试，并明确禁止对主观视觉审美硬写同义反复的假单元测试。

## When to reach for it

输入 `/tdd` 或在构建可测管线与工具逻辑时自动启用。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

依赖 `codebase-design` 的接缝词汇，由 `implement` 驱动运行，重构环节留给 `code-review`。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
