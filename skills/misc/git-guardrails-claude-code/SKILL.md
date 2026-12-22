---
name: git-guardrails-claude-code
description: 为 Claude Code 安装 PreToolUse Bash Hook，在执行前拦截危险的 Git 与 Git LFS 命令（push、reset --hard、clean、branch -D、lfs prune、lfs unlock --force/-f 等）。
---

# 配置 Git 安全护栏（Claude Code）

为 Claude Code 配置 `PreToolUse` Hook，在执行前拦截高危 Git 与 Git LFS 命令。

> **适用范围与前提限制**：本方案**仅覆盖 Claude Code 的 `Bash` 工具**，且脚本**依赖 `jq`**（Windows Git Bash 若未安装 `jq`，脚本会向 stderr 输出警告并放行 `exit 0`，避免静默失效）。PowerShell 工具（`pwsh` / `powershell`）不会经过 Claude Code 的 `Bash` matcher，如需拦截 PowerShell 中的危险命令，请改用共享 Hook 或 `cc-safety-net` 等跨 Shell 护栏。

## 拦截清单

- `git push`（所有变体，含 `--force`）
- `git reset --hard`
- `git clean -f` / `git clean -fd`
- `git branch -D`
- `git checkout .` / `git restore .`
- `git lfs prune`（**放行只读的 `--dry-run`**）
- `git lfs unlock --force` / `git lfs unlock -f`（任意参数顺序）

命中拦截后，Claude 会看到拦截原因与返回码 `2`，提示受保护的远程分支或二进制/LFS 资产须由人类显式执行。

## 安装步骤

### 1. 确认作用范围

询问用户：仅对**当前项目**生效（`.claude/settings.json`），还是对**所有项目**全局生效（`~/.claude/settings.json`）？

### 2. 复制 Hook 脚本

内置脚本位于：[scripts/block-dangerous-git.sh](scripts/block-dangerous-git.sh)

按作用范围复制到目标位置（保持 LF 换行）：

- **项目级**：`.claude/hooks/block-dangerous-git.sh`
- **全局级**：`~/.claude/hooks/block-dangerous-git.sh`

执行 `chmod +x` 赋予可执行权限。

### 3. 在 settings.json 中注册 Hook

添加到对应的配置文件：

**项目级**（`.claude/settings.json`）：

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-git.sh"
          }
        ]
      }
    ]
  }
}
```

**全局级**（`~/.claude/settings.json`）：

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "~/.claude/hooks/block-dangerous-git.sh"
          }
        ]
      }
    ]
  }
}
```

若 `settings.json` 已存在，将 Hook 合并进现有的 `hooks.PreToolUse` 数组，不要覆盖其他配置。

### 4. 按需增删规则

询问用户是否还要按团队规范补充或移除其他拦截模式（例如额外的受保护分支或工具命令），按确认结果编辑已复制的脚本。

### 5. 自检验证

运行以下快速测试：

```bash
echo '{"tool_input":{"command":"git push origin main"}}' | <path-to-script>
echo '{"tool_input":{"command":"git lfs unlock a.uasset --force"}}' | <path-to-script>
echo '{"tool_input":{"command":"git lfs unlock -f a.uasset"}}' | <path-to-script>
echo '{"tool_input":{"command":"git lfs prune"}}' | <path-to-script>
echo '{"tool_input":{"command":"git lfs prune --dry-run"}}' | <path-to-script>
```

前四条应返回退出码 `2` 并在 stderr 打印 `BLOCKED` 信息；最后一条 `--dry-run` 应返回退出码 `0` 放行。
