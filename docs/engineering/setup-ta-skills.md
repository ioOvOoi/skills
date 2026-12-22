## What it does

初始化游戏或技术美术仓库的基础配置：自动扫描 UE5 (`.uproject`)、Godot 4 (`project.godot`) 与 DCC 工具目录，生成 `docs/agents/ta-stack.md`（锁定二进制资产保护红线与无头命令行入口）、任务追踪器配置与 `GLOSSARY.md` 领域文档约定。

## When to reach for it

仅限用户手动输入 `/setup-ta-skills` 触发。每个新工程在首次运行工程流技能前执行一次即可。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

属于一次性工程初始化步骤，为后续 `grill-with-docs`、`to-spec`、`to-tickets`、`implement`、`asset-validation` 与 `code-review` 提供统一的引擎栈与追踪器契约。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
