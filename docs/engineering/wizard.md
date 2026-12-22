## What it does

基于免改动的交互式终端模板 `template.sh`，生成分步引导人工完成本机操作的向导脚本（绑定引擎 CLI 路径、配置 Perforce/LFS 凭证、填写构建密钥或执行无 API 的编辑器 GUI 点击步骤）。

## When to reach for it

输入 `/wizard` 或当 Agent 撞上必须由人类亲手完成的配置墙时自动启用。

## It's working if

- 输出完全贴合当前工程的引擎栈（UE5 / Godot 4 / DCC）与 `GLOSSARY.md` 术语，零 Web 前端无关假设。
- 严格遵守 `docs/agents/ta-stack.md` 中的二进制资产安全边界与目标平台性能预算。

## Where it fits

独立人机协同工具，消除在聊天框反复口述繁琐配置步骤的摩擦。 全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
