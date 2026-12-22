## What it does

将规格书拆解为带阻塞依赖边的端到端“曳光弹（Tracer Bullet）”垂直切片任务单（打通源资产 -> 管线/Shader -> 引擎内测试场验收），针对大批量材质实例迁移采用 Expand-Contract 扩缩策略，并保护二进制资产串行互斥。

## When to reach for it

仅限用户手动输入 `/to-tickets` 触发，拆单草案经用户确认粒度与依赖边后写入本地 `.scratch/` 或在线追踪器。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

紧接在 `to-spec` 之后，产出的切片单交由 `implement` 逐单推进或 `implement-spec` 编排推进。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
