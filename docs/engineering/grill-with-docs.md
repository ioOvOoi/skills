## What it does

在工程目录内对技术美术方案进行多轮设计树深度拷问（覆盖渲染路径、目标硬件帧预算、美术参数手感与极端光照边界），同时实时更新 `GLOSSARY.md` 与高逆转成本的 `docs/adr/`。

## When to reach for it

仅限用户手动输入 `/grill-with-docs` 触发。凡在工程目录内构思改动均应由此起步；无目录空手构思则改用 `/grill-me`。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

位于主干工作流第 1 步，内部驱动 `grilling` 与 `domain-modeling`，产出的共识直接喂给 `prototype`、`to-spec` 或 `implement`。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
