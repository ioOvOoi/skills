---
name: wizard
description: "生成交互式 Bash 终端向导脚本，一步步引导人工完成只有人类能执行的操作（如绑定本地 UE5/Godot 可执行路径、配置 Perforce/Git LFS 与构建平台密钥、点击无命令行 API 的编辑器初始化菜单、或执行一次性管线迁移）。Agent 自己能直接跑完的操作请勿调用本技能。"
---

# Wizard (人机协同交互向导生成器)

技术美术管线落地时，总会撞上几步 AI 无法越俎代庖的墙：在本机查找并绑定几十 GB 虚幻引擎的自定义安装目录、登录 Perforce / Steamworks / 构建服务器后台复制 Token、或在 DCC / 引擎 GUI 里手工勾选一个没有暴露给 Python/CLI 的项目工程开关。

与其每次在聊天框里贴一大长串步骤让人眼花缭乱漏点一步，不如直接基于本技能自带的 [template.sh](template.sh) 生成一个体验丝滑的交互式终端向导脚本（支持跨平台打开网页/目录、分步进度条、密码隐藏输入、幂等写入 `.env` 与 GitHub Secrets、危险操作前二次确认）。**Windows 环境下需通过 Git Bash 或 WSL 运行该 Bash 向导脚本**（不支持原生 `cmd.exe` 或 PowerShell 直接执行）。

**永远不要手工改动 `template.sh` 中 `STAGES` 标记线以上的公共库代码**，你的任务只是摸清步骤并编写各个 `stage`。向导脚本默认是一次性工具（放在临时目录或 `scripts/` 下用完即删；若属于新美术/新机器入职必跑的环境初始化流程，则提交入库并链入 README）。

## 执行流程

### 1. 盘点仓库现状并界定人工步骤

先读工程里的 `.env*`、`README`、`docs/agents/ta-stack.md`、构建脚本与 `.github/workflows/*`，绝不冷启动瞎问。整理出有序的阶段清单以及每个阶段采集的变量（从哪拿、写进 `.env` 还是 CI Secret、是否需脱敏隐藏输入），请用户一眼确认。

### 2. 写清零歧义的操作路径

每个 `stage` 只聚焦一件小事（因为切换 stage 会清屏保持专注），给出陌生人也能闭眼照做的精确菜单路径（如：“打开 Unreal Editor -> Edit -> Plugins -> 搜索 `Python Editor Script Plugin` -> 勾选启用并点击 Restart Now”）。遇到不确定的第三方后台界面先查文档或问清用户，绝不编造不存在的按钮名。

### 3. 生成、静态校验并交付

复制 `template.sh` 到目标路径，按依赖顺序把示例 stage 替换为真实 `stage`，并更新 `TOTAL_STAGES` 与实际阶段数一致。编写 `stage` 时使用公共库提供的全部辅助函数：

- `stage`：清屏并显示当前阶段进度（每个 `stage` 只聚焦一件小事，防止需要人工对照的信息滚出屏幕）
- `say` / `step`：输出普通说明与操作步骤要点
- `open_url`：跨平台打开网页或链接（含 WSL / Git Bash）
- `ask` / `ask_secret`：读取普通输入或隐藏秘密输入（重跑时支持保留已有 `.env` 值）
- `write_env`：幂等写入或更新 `.env` 键
- `set_secret` / `set_var`：通过 `gh` 写入 GitHub Actions Secret 或非秘密 Variable
- `pause` / `confirm`：等待人工完成手动操作，或在危险操作前做 `y/N` 确认

遵循模板护栏：**先 `open_url` 打开页面再向用户索要对应值**；敏感凭证一律用 `ask_secret`；所有需本地持久化的值都用 `write_env`；仅 CI 真正需要的密钥才调 `set_secret`；**不可逆动作前必须先调 `confirm`**。不要改动标记线以上的公共库代码。

校验与交付步骤：

1. 运行 `bash -n <script>`（若有 `shellcheck` 一并运行）并 `chmod +x <script>`。
2. **不要由 Agent 自己端到端运行该脚本**（它会弹浏览器并阻塞等待人工按键），改用静态走读核对：步骤 1 列出的每个采集变量都被采集且写入了预定位置，且**每个 `set_secret` 名称都与 CI 工作流中的 `secrets.*` 引用精确匹配**。
3. 向用户提供运行命令（Windows 环境明确提示使用 Git Bash 或 WSL 执行）。若属于可复用的环境初始化流程，提交入库并链入 README。
