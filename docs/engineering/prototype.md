## What it does

构建回答单一设计问题的抛弃式快速原型，分双分支：`LOOKDEV.md`（在隔离校准场景中对比 3 套结构差异化的材质/VFX 变体与 GPU 耗时）与 `PIPELINE-LOGIC.md`（剥离编辑器 UI 的纯逻辑无头脚本或单文件 HTML 可视化调试器）。

## When to reach for it

输入 `/prototype` 或在对话需要实机视觉/数据试跑验证时由 Agent 调用。原型定案后仅将胜出方案正式重写合入主干，原型本身归档至 `prototype/<name>` 分支。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

主干流第 2 步的可选验证支线，也常作为 `wayfinder` 中的 `prototype` 类型决策单被调用。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
