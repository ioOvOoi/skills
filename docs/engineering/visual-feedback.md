## What it does

建立游戏技术美术的“多模态视觉与实时编辑器闭环”，消除纯文本编码 Agent 的运行时眼盲（Runtime-Blindness）：优先按五步安全事务纪律驱动已连接的 MCP 服务（UE 5.8+ 官方 Unreal MCP、Godot MCP、Blender MCP）实时读取编译状态并抓取视口；无 MCP 时自动回退到命令行离屏抓帧与 2x2 四宫格诊断图（Beauty Lit + Unlit Albedo + Normal + Roughness/Wireframe），由 Agent 亲自读图自检后再交付。

## When to reach for it

输入 `/visual-feedback` 手动触发，或在编写/修改 Shader、材质脚本、ComfyUI 贴图合成、Houdini/Blender 网格生成与场景灯光时由 Agent 自动启用。

## It's working if

- Agent 不再把未经编译验证或明显全黑、法线绿通道反相、UV 接缝撕裂的半成品直接丢给你手测。
- 使用实时 MCP 操作编辑器前始终遵守“先建退路、先读后写、单步可逆、看图核对磁盘 Diff”的安全边界。

## Where it fits

串联在快车道（Quick Track）以及标准生产流 `implement`、`prototype`、`diagnosing-bugs` 的验证环节。全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
