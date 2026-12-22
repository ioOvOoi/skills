## What it does

面向单次会话装不下的大型技术美术开荒工程，在任务追踪器上建立 `wayfinder:map` 决策地图，以 `research`、`prototype`、`grilling`、`task` 四类决策单逐个拨开战争迷雾，只产出扎实决策而不贸然写生产代码。

## When to reach for it

仅限用户手动输入 `/wayfinder` 触发（建图与逐单推进双模式）。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

超大型迷雾工程的前置领航器，当地图迷雾清零后移交给 `to-spec` 汇入常规构建主干流。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
