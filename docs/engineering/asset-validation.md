## What it does

指导构建与运行双端同源（编辑器一键触发 + 命令行 Headless 无头门禁）的游戏资产自动化校验器，覆盖命名拓扑、贴图尺寸/压缩/sRGB、网格 LOD/UV/骨骼权重及母材质引用检查。

## When to reach for it

输入 `/asset-validation` 手动调用，或在处理资产管线门禁、导入检查脚本与防回归规则时由 Agent 自动加载。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

常与 `tdd`、`implement`、`diagnosing-bugs`（防回归阶段）和 `retro`（将踩坑固化为自动检查）配合使用。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
