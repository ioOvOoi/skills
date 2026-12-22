---
name: wizard
description: "生成交互式 Bash 终端向导脚本，一步步引导人工完成只有人类能执行的操作（如绑定本地 UE5/Godot 可执行路径、配置 Perforce/Git LFS 与构建平台密钥、点击无命令行 API 的编辑器初始化菜单、或执行一次性管线迁移）。Agent 自己能直接跑完的操作请勿调用本技能。"
---

# Wizard (人机协同交互向导生成器)

技术美术管线落地时，总会撞上几步 AI 无法越俎代庖的墙：在本机查找并绑定几十 GB 虚幻引擎的自定义安装目录、登录 Perforce / Steamworks / 构建服务器后台复制 Token、或在 DCC / 引擎 GUI 里手工勾选一个没有暴露给 Python/CLI 的项目工程开关。

与其每次在聊天框里贴一大长串步骤让人眼花缭乱漏点一步，不如直接基于本技能自带的 [template.sh](template.sh) 生成一个体验丝滑的交互式终端向导脚本（支持跨平台打开网页/目录含 Windows Git Bash & WSL、分步进度条、密码隐藏输入、幂等写入 `.env` 与 GitHub Secrets、危险操作前二次确认）。

**永远不要手工改动 `template.sh` 中 `STAGES` 标记线以上的公共库代码**，你的任务只是摸清步骤并编写各个 `stage`。向导脚本默认是一次性工具（放在临时目录或 `scripts/` 下用完即删；若属于新美术/新机器入职必跑的环境初始化流程，则提交入库并链入 README）。

## 执行流程

### 1. 盘点仓库现状并界定人工步骤

先读工程里的 `.env*`、`README`、`docs/agents/ta-stack.md`、构建脚本与 `.github/workflows/*`，绝不冷启动瞎问。整理出有序的阶段清单以及每个阶段采集的变量（从哪拿、写进 `.env` 还是 CI Secret、是否需脱敏隐藏输入），请用户一眼确认。

### 2. 写清零歧义的操作路径

每个 `stage` 只聚焦一件小事（因为切换 stage 会清屏保持专注），给出陌生人也能闭眼照做的精确菜单路径（如：“打开 Unreal Editor -> Edit -> Plugins -> 搜索 `Python Editor Script Plugin` -> 勾选启用并点击 Restart Now”）。遇到不确定的第三方后台界面先查文档或问清用户，绝不编造不存在的按钮名。

### 3. 生成、静态校验并交付

复制 `template.sh` 到目标路径，填入各 `stage` 并更新 `TOTAL_STAGES`。运行 `bash -n <script>`（若有 `shellcheck` 一并检查）并 `chmod +x`。**不要由 Agent 自己端到端运行该脚本**（它会弹浏览器并阻塞等待人工按键），通过静态走读确认每个采集变量都落到了指定位置后，告诉用户运行命令即可。
