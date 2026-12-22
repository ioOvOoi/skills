# 标准安装说明

以下为 `ioovooi/skills` (`dev` 技术美术分支) 的标准安装方式。

## 方式一：本地克隆 + 软链接（最推荐个人迭代工作流）

直接将你自己的 `dev` 分支克隆到本机并链接到全局技能目录。平时在项目中觉得哪个技能还能更贴合你的习惯，改完 `SKILL.md` 立即全局生效，`git pull` / `git push` 即可多机同步：

```bash
git clone -b dev https://github.com/ioovooi/skills.git ~/ta-skills
```

- **Windows (PowerShell，无需管理员权限)**:

```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\ta-skills\scripts\link-skills.ps1"
```

- **macOS / Linux / Git Bash**:

```bash
bash ~/ta-skills/scripts/link-skills.sh
```

## 方式二：通过各 Agent 插件 / 技能管理器安装

- **Claude Code / Cursor / Codex / Windsurf (skills.sh)**:

```bash
npx skills@latest add https://github.com/ioovooi/skills/tree/dev -a <agent>
```

- **Gemini CLI**:

```bash
gemini skills install https://github.com/ioovooi/skills.git --path skills/engineering
gemini skills install https://github.com/ioovooi/skills.git --path skills/productivity
```

注意：本地软链接与插件市场安装二选一即可，避免同一技能在列表里重复出现两次。
