---
name: git-guardrails-claude-code
description: "为 Claude Code 配置 PreToolUse 安全钩子，在危险 Git 命令（git push, reset --hard, clean -fd, checkout ., branch -D 等）执行前自动拦截，防止误毁未提交的二进制美术资产（.uasset/.umap/贴图）或强推污染远端 LFS 仓库。"
---

# Setup Git Guardrails (游戏工程 Git 安全护栏)

游戏工程包含大量无法靠记事本找回的二进制美术资产与未入库测试资源。一旦 AI Agent 擅自执行 `git clean -fd`、`git reset --hard` 或 `git checkout .`，本地刚调好还没保存提交的贴图、模型与场景就会瞬间灰飞烟灭。

本技能配置一个 `PreToolUse` 拦截钩子，在以下破坏性命令执行前直接阻断并向 Agent 返回越权警告：
- `git push`（含 `--force`，确保推送远端特别是大体积 LFS 推送永远由你本人把关）
- `git reset --hard`
- `git clean -f` / `git clean -fd`
- `git branch -D`
- `git checkout .` / `git restore .`

## 配置步骤

1. **确认生效范围**：询问用户是仅针对**当前游戏工程**（`.claude/settings.json`）还是**本机所有工程全局生效**（`~/.claude/settings.json`，强烈推荐全局开启）。
2. **复制拦截脚本**：将本技能自带的 [scripts/block-dangerous-git.sh](scripts/block-dangerous-git.sh) 复制到对应目录的 `hooks/block-dangerous-git.sh` 并赋予可执行权限 `chmod +x`。
3. **合并写入 `settings.json`**：在 `hooks.PreToolUse` 数组中合入 `Bash` 匹配钩子（切勿覆盖用户原有的其他配置）。
4. **定制与自检**：询问用户是否还想额外封禁其他高危命令（如 `git lfs prune` 或 `p4 revert`），随后运行管道模拟输入验证返回码为 `2` 且打印 `BLOCKED` 提示。
