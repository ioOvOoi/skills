## What it does

用技术美术熟悉的“节点连线图”直觉改造代码注释：在多阶段 Shader（`.gdshader` / `.ush` / `.hlsl`）、Houdini VEX 与跨软件 Python/GDScript 管线函数顶部嵌入**左脊柱开放式流程图**（彻底规避中英文等宽字体右边框错位问题），直接在连线上标明坐标空间转换、数值范围与贴图 `RGBA` 通道语义，并用 `[1]`、`[2]` 路标与正文代码段联动；同时清除毫无信息量的复读机行内注释。

## When to reach for it

- **自动护航**：在 `/implement`、`/shader-lookdev` 或 `/dcc-comfy-pipeline` 编写复杂着色器与多步骤管线代码时自动生效。
- **手动点名改造**：随时输入 `/visual-code-comments <文件路径>`，在不改变任何一行代码运行逻辑的前提下，为难懂的 AI 生成代码或历史祖传代码无损加装流程图导航。

## It's working if

- 打开任何复杂 Shader 或管线脚本，前 10 行注释就能让你像看节点图一样看清输入、空间变换、通道拆包与分支出口，且在 VS Code、Rider、Godot 与 Houdini 编辑器中线条全部整齐对齐。
- `/code-review` 会自动揪出“改了代码却忘了同步更新顶部流程图”的过期注释。

## Where it fits

贯穿于 `implement`、`shader-lookdev`、`dcc-comfy-pipeline` 的编码阶段，并由 `code-review` 监督图文一致性。全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
