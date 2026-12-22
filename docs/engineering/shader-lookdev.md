## What it does

承载 UE5 (HLSL / `.ush` / Material Graph) 与 Godot 4 (`.gdshader` / `.gdshaderinc`) 的着色器开发与性能优化纪律：窄美术语义接口、静态开关变体管控、顶点阶段前移、ORM 线性通道打包、大世界/半精度防 NaN 保护以及标准 Lookdev Gym 验收。

## When to reach for it

输入 `/shader-lookdev` 手动调用，或在编写、修改、审查材质与 Shader 代码时由 Agent 自动加载。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

作为底层专业纪律支撑 `implement`、`prototype`（Lookdev 分支）与 `code-review`。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
