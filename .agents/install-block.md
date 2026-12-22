# 标准安装说明

以下为 `ioOvOoi/skills`（`dev` 技术美术分支）的标准安装方式。

> 本地链接、插件包与外部技能管理器（如 Magpie Library）**三选一**即可，避免技能重复或语义覆盖。

## 方式一：本地克隆 + 软链接（维护者 `dev-only` 工作流）

`scripts/link-skills.ps1` 与 `scripts/link-skills.sh` 仅为维护者本地调试脚本。若本机已使用 Magpie Library 等外部技能管理器托管同名上游技能，请勿直接覆盖安装。

```bash
git clone -b dev https://github.com/ioOvOoi/skills.git ~/ta-skills
```

- **Windows (PowerShell，无需管理员权限)**:

```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\ta-skills\scripts\link-skills.ps1"
```

默认链接到 `~/.claude/skills` 与 `~/.agents/skills`，可选 `-IncludeAgy`（`~/.gemini/config/skills`）、`-IncludePi`（`~/.pi/agent/skills`）；遇到真实目录或指向仓库外部的联接时默认跳过，仅传 `-Force` 才会备份并重建联接。

- **macOS / Linux / Git Bash**:

```bash
bash ~/ta-skills/scripts/link-skills.sh
```

## 方式二：通过各 Agent 插件 / 技能管理器安装

- **Claude Code / Cursor / Codex / Windsurf (skills.sh)**:

```bash
npx skills@latest add https://github.com/ioOvOoi/skills/tree/dev -a <agent>
```

- **Gemini CLI**:

`gemini skills install` 默认拉取仓库默认分支 `main`。请待 `dev` 合入 `main` 后再执行远端安装命令，否则装到的是未包含 TA 改造的原版技能：

```bash
gemini skills install https://github.com/ioOvOoi/skills.git --path skills/engineering
gemini skills install https://github.com/ioOvOoi/skills.git --path skills/productivity
```

合入 `main` 前如需试用 `dev` 分支，请先本地克隆再从本地路径安装：

```bash
git clone -b dev https://github.com/ioOvOoi/skills.git ~/ta-skills
gemini skills install ~/ta-skills/skills/engineering
gemini skills install ~/ta-skills/skills/productivity
```
