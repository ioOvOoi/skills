## What it does

针对渲染闪烁、NaN 黑块、大世界精度抖动、GPU/CPU 掉帧及打包 Cook 崩溃的六阶段诊断闭环：拒绝无闭环盲猜，强制先建立秒级变红的复现命令或假彩色探针/固定机位测试场，最小化裁剪后再验证 3~5 个可证伪假设。

## When to reach for it

输入 `/diagnosing-bugs` 或在报告画面异常、报错、掉帧时由 Agent 自动启用。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

三大问题入口匝道之一，修复收尾清理 `[DEBUG-...]` 标记后建议衔接 `retro` 加固自动化防线。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
