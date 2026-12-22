## What it does

提供面向母材质架构、Shader 函数库与编辑器/DCC 工具链的“深模块（Deep Module）”设计语言（模块、接口、实现、深度、接缝、适配器、杠杆率、局部性）、删除测试以及 Design-It-Twice 多方案并行推演模式。

## When to reach for it

输入 `/codebase-design` 或在设计模块边界、剥离无头工具内核、收敛母材质参数表面时自动启用。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

作为全套工程技能共享的底层架构词典，支撑 `tdd`、`improve-codebase-architecture` 与 `to-spec`。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
