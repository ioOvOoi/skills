## What it does

`wizard` 生成一个**交互式终端向导脚本**，一步步引导人类完成只有人工能亲自执行的操作：绑定本机 UE5/Godot/DCC 可执行文件路径、配置 Perforce/Git LFS 与构建机密钥、点击无命令行 API 的编辑器菜单初始化项，或跑一次性的管线迁移切流。

它的关键约束是**只写脚本、不替你输入密钥、也不接管能全自动完成的步骤**：Agent 自己能跑完的命令绝不要套向导；需要人类点的页面和填的凭证，由脚本通过隐藏输入直接写入 `.env` 或密钥存储，避免明文密码流经对话上下文。

## When to reach for it

**调用模式**：Model-invoked。可手动输入 `/wizard`，也会在构建过程中撞上“只有人能点或填凭证”的环节时自动触发（避免往聊天框里倒一堆冗长的手工步骤清单）。

| 场景 | 选用技能 |
| --- | --- |
| 配置本机路径、MCP/LFS/CI 密钥、人工 GUI 点击步骤或一次性迁移 | `wizard` |
| 初始化本仓库的 `docs/agents/*.md` 契约文件 | [setup-ta-skills](./setup-ta-skills.md) |
| Agent 自己能通过 CLI 直接完成的操作 | 直接执行，不用 `wizard` |

## Prerequisites

- 随技能自带脚本骨架 [template.sh](../../skills/engineering/wizard/template.sh)（Bash 交互模板）。Windows 下需在 Git Bash / WSL 中运行，或按等价交互逻辑确认本地 shell 环境。

## Common questions

**我的 API 密钥或 Perforce 密码会不会漏进模型上下文里？**

只要你是在终端里运行生成的向导脚本、通过隐藏回显（silent prompt）输入，明文就不会经过对话窗口。唯一会泄漏的情况是你在讨论阶段直接把密钥粘贴进聊天框里。

**第 3 步填错了一个路径或参数，能点“上一步”回退吗？**

没有中途回退按钮，直接按 Ctrl-C 重新跑一遍即可。因为已经写入配置文件的值会在下次运行时作为默认值回显，一路按回车跳过填对的步骤、只重填错的那一项，重跑成本很低。

**它能自动检查第三方后台里我到底有没有建好账号吗？**

不能。它会先扫本地仓库（`.env`、CI `secrets.*` 引用、配置文件）判断缺什么键，但不会登录外部控制台探测。如果某步已经在本机落盘它会默认沿用，如果账号建好了但密钥还没存到本地，向导仍会引导你打开对应页面取回来。

## It's working if

- 在写出任何脚本前，先列出了分阶段清单及每阶段产出的配置项/变量，等你确认范围。
- 凡是需要去网页或后台拷贝凭证的步骤，脚本先自动打开或给出对应 URL，再让你输入值，且密钥输入不回显到终端滚动历史。
- 每个交互阶段控制在一屏之内；Ctrl-C 中断后重跑能复用已保存默认值；末尾分别列清“已写入项”与“仍需人工收尾项”。

## Where it fits

**角色**：人机协同独立工具（Reach-for-it-anytime Standalone）。

**相邻技能**：和 [setup-ta-skills](./setup-ta-skills.md) 互为补充（后者只负责配置本技能集的 `docs/agents/`，本技能负责其余一切人工环境与密钥配置）；常在 [implement](./implement.md) 落地需要凭证或外部切换的功能时被顺手调用。总路由见 [ask-ta](./ask-ta.md)，源定义见 [SKILL.md](../../skills/engineering/wizard/SKILL.md)。
