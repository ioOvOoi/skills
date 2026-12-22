## What it does

针对指定基准提交以来的改动启动两个互不干扰的并行子智能体审查：**Standards 轴**（仓库规范 + TA 坏味道基线：变体爆炸、逐像素浪费、数值脆弱点、暴露底层管线、每帧轮询、UI 绑死批处理、硬编码资产路径）与 **Spec 轴**（需求与性能预算核对）。

## When to reach for it

输入 `/code-review` 手动审查分支/PR，或由 `implement` / `implement-spec` 在收尾时自动调用。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

主干流收尾质量门禁，独立输出双轴报告而不混合重排。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
