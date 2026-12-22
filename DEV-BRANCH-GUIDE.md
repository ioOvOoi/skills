# 如何将此 TA 定制版推送到你的 `ioovooi/skills` (`dev` 分支)

当前归档已基于你上传的 `ioovooi/skills` (`6634aff`) 完成了面向 **游戏技术美术（UE5 / Godot 4 / Shader / DCC 管线）** 的全量重构，并通过了全部 frontmatter、插件清单同步与链接校验。

## 推送到 GitHub `dev` 分支（保留完整原有提交历史）

在你本地已克隆的 `ioovooi/skills` 仓库根目录中，打开终端（PowerShell 或 Git Bash）执行以下两选一流程：

### 方法 A：直接应用补丁文件（最干净，一条命令同步增删改与目录重命名）

将 `ta-dev-branch.patch` 放到仓库外层目录，然后在仓库内执行：

```bash
git checkout -b dev
git apply ../ta-dev-branch.patch
python scripts/check-repo.py
git add -A
git commit -m "feat(ta): adapt workflow skills for Game Technical Art (UE5 & Godot 4)"
git push -u origin dev
```

### 方法 B：解压覆盖工作区

1. 在本地仓库切换新分支：`git checkout -b dev`
2. 删除旧版遗留目录（防止与重命名后的新技能并存）：
   - `skills/engineering/ask-matt`
   - `skills/engineering/setup-matt-pocock-skills`
   - `skills/engineering/prototype/UI.md` 与 `LOGIC.md`
   - `skills/in-progress/setup-ts-deep-modules`
   - `skills/misc/migrate-to-shoehorn` 与 `scaffold-exercises`
3. 将 `ioovooi-skills-ta-dev.zip` 解压并覆盖到仓库根目录。
4. 提交并推送到远端 `dev` 分支：

```bash
git add -A
git commit -m "feat(ta): adapt workflow skills for Game Technical Art (UE5 & Godot 4)"
git push -u origin dev
```

## 本机立即启用

推送或覆盖完成后，直接运行仓库自带的一键链接脚本，把 `dev` 分支挂载到你的 AI 编程工具（Claude Code / Codex / Cursor 等）：

- **Windows PowerShell**: `powershell -ExecutionPolicy Bypass -File .\scripts\link-skills.ps1`
- **macOS / Linux / Git Bash**: `./scripts/link-skills.sh`

之后打开你的 UE5 或 Godot 4 项目目录，输入 `/setup-ta-skills` 初始化项目栈，或者随时输入 `/ask-ta` 查看完整技术美术工作流！
