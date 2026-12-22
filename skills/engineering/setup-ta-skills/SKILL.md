---
name: setup-ta-skills
description: "初始化游戏或技术美术仓库配置：自动识别 UE5 / Godot 4 / Houdini / Blender / ComfyUI 工具栈、检查 Git + Git LFS (.gitattributes / .gitignore) 资产防爆仓规范、配置任务追踪器与 GLOSSARY 领域文档。每个工程首次使用前运行一次。"
disable-model-invocation: true
---

# Setup TA Skills (初始化全栈技术美术工程配置)

为当前游戏工程、DCC 管线库或 ComfyUI 工具仓库建立工程技能所需的上下文契约：

- **全栈技术美术契约 (`docs/agents/ta-stack.md`)**：识别 UE5 / Godot 4 / Houdini (`hython`) / Blender (`blender -b`) / ComfyUI API 环境、无头 CLI 命令、**二进制资产读写红线**与目标平台预算
- **Git + Git LFS 健康度体检**：核查 `git lfs env`、`.gitattributes`（防止 `.uasset`/`.blend`/`.hip*`/`.hda*`/`.exr` 漏配 LFS）与 `.gitignore`（防止 `.safetensors` 大模型权重、`*.blend1`、`backup/`、`Saved/`、`.godot/` 爆仓）
- **任务追踪器 (`docs/agents/issue-tracker.md`)**：默认推荐极简本地 `.scratch/` Markdown 或 GitHub / GitLab Issues
- **分诊标签与领域文档 (`docs/agents/triage-labels.md` & `domain.md`)**：分诊角色映射与 `GLOSSARY.md` / `docs/adr/` 消费规范

先自动扫描工程现状，一次性向用户汇报发现并附上推荐默认值，经确认后写入。

## 执行流程

### 1. 自动扫描全栈环境与 Git LFS 状态 (Explore)

提问前先全面探测当前目录与本机可用 CLI，绝不盲猜：

- **引擎、DCC 与 ComfyUI 探测**：
  - **UE5**：查找 `*.uproject`、`Config/DefaultEngine.ini`、`Shaders/*.ush`、`Plugins/`、`Content/` 及本机 `UnrealEditor-Cmd` 路径。
  - **Godot 4**：查找 `project.godot`（渲染器配置）、`addons/`、`*.gdshader*` 及本机 `godot` 命令。
  - **Houdini**：查找 `*.hip*`、`*.hda*`、`vex/`、`otls/` 目录及本机 `hython` 命令。
  - **Blender**：查找 `*.blend`、Blender Python 插件/导出脚本及本机 `blender` 命令。
  - **ComfyUI**：查找仓库内的工作流 JSON 目录（区分 UI JSON 与 API JSON）、桥接脚本，以及环境变量 `COMFYUI_URL` 或本地 `127.0.0.1:8188` 配置引用。
  - **MCP 实时桥接探测**：检查 `.mcp.json`、`~/.claude/settings.json`、`~/.claude.json`、`.cursor/mcp.json`、Pi（`~/.pi/agent/mcp.json`）、Antigravity（`~/.gemini/config/mcp_config.json`）、Codex（`~/.codex/config.toml`）或引擎插件列表（如 UE 5.8+ `UnrealMCP`、`addons/godot_ai_bridge`、`godot-mcp`、`blender-mcp`、`bread` RenderDoc Bread MCP、`renderforge`），记录哪些实时编辑器桥接已就绪。注：Windows 下 `UnrealEditor-Cmd`、`blender`、`hython` 常不在 `PATH`，需检查常见安装目录或请用户指定绝对路径；UE 5.7 无官方 `Unreal MCP`（需 5.8+），回退到第二梯队无头抓图或 `bread` / `renderforge`。
  - **Lookdev Gym**：查找含 `Gym`、`Lookdev`、`Calibration` 字样的测试关卡/场景。
- **Git + Git LFS 专项体检**：
  - 检查 `git remote -v`、`git lfs version`、`.gitattributes` 与 `.gitignore`；
  - 对照本技能自带的 [gitattributes-ta.template](./gitattributes-ta.template) 与 [gitignore-ta.template](./gitignore-ta.template)，检查当前仓库用到的二进制资产后缀（`.uasset`, `.umap`, `.blend`, `.hip*`, `.hda*`, `.fbx`, `.glb`, `.exr`, `.hdr`, `.png`, `.tga`）是否已正确纳入 `filter=lfs`，以及 `.gitignore` 是否已拦截 `*.safetensors`、`*.ckpt`、`*.blend1`、`backup/`、`Binaries/`、`Intermediate/`、`Saved/`、`DerivedDataCache/`、`.godot/` 等缓存和临时产物（并确认未误忽略 `*.import`、`*.uasset` 等真源）！
- **既有引导与领域文件**：检查 `CLAUDE.md` / `AGENTS.md`、`GLOSSARY.md` / `GLOSSARY-MAP.md`、`docs/adr/`、`docs/agents/`、`.scratch/` 及是否安装了 `triage` 技能。

### 2. 汇报体检结果并分段确认

先简明汇报探测到的引擎/DCC/ComfyUI 组合以及 **Git LFS 体检结论**（若发现漏配 `.gitattributes` 或 `.gitignore` 缺大模型/临时文件防爆仓规则，直接主动提议一键补齐！）。随后按顺序确认：

- **分段 A：技术美术全栈配置与 Git LFS 护栏 (`ta-stack.md` + `.gitattributes`/`.gitignore` 补齐)**：展示推断出的引擎/DCC/ComfyUI 路径、Lookdev Gym 路径、默认帧预算以及建议增补的 Git LFS 追踪规则，请用户确认或微调。
- **分段 B：任务追踪器 (`issue-tracker.md`)**：个人/小团队优先推荐轻量的 Local Markdown（[issue-tracker-local.md](./issue-tracker-local.md)）或 GitHub Issues（[issue-tracker-github.md](./issue-tracker-github.md)），亦提供 GitLab Issues（[issue-tracker-gitlab.md](./issue-tracker-gitlab.md)）；无内置 Jira 模板（使用 Jira 的团队可参照上述模板自建）。
- **分段 C：分诊标签**（仅当安装了 `triage` 时询问是否沿用默认五标签）。
- **分段 D：领域文档布局**（默认单上下文根目录 `GLOSSARY.md` + `docs/adr/`；仅当仓库跨独立 DCC 插件子仓与引擎子仓且界限分明时询问是否启用 `GLOSSARY-MAP.md`）。

### 3. 预览确认并落盘

- 若 `CLAUDE.md` 存在则编辑 `CLAUDE.md`，否则若 `AGENTS.md` 存在则编辑 `AGENTS.md`（均不存在则询问用户创建哪一个），原地更新 `## Agent skills` 极简导航指针块（指向 `docs/agents/ta-stack.md`、`issue-tracker.md`、`domain.md` 及可选的 `triage-labels.md`）。
- 基于本目录模板写出 `docs/agents/*.md`；若用户同意补齐 Git LFS 与忽略规则，参考 [gitattributes-ta.template](./gitattributes-ta.template) 与 [gitignore-ta.template](./gitignore-ta.template) 合并更新 `.gitattributes` 与 `.gitignore`（保留用户已有自定义规则，绝不粗暴覆盖）。

### 4. 完成提示

告知初始化完成，提醒后续可随时手工调整 `docs/agents/ta-stack.md`，现在即可使用 `/grill-with-docs` 开启新需求或输入 `/ask-ta` 浏览完整工作流。
