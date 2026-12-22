## What it does

定义技术美术 PR / MR 描述的标准形态：最小直观的管线图/Shader 数据流图 + 同机位视口截图/RenderDoc/Profiler 前后对比硬证据 + 单向门/双向门风险（二进制重存、Redirector、UID 爆炸半径）评估。

## When to reach for it

输入 `/pr` 或在 Agent 撰写 PR / MR 描述正文时自动启用。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

位于 `implement` / `code-review` 之后的交付呈现环节。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
