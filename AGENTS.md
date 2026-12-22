# 仓库维护规范 (TA Dev Branch)

技能按职责存放在 `skills/` 下的五个分桶目录中：

- `engineering/`: 游戏技术美术（UE5 / Godot 4 / Shader / DCC 管线 / 编辑器工具）日常核心工程技能
- `productivity/`: 通用设计与协作效率技能（拷问、交接、异步问卷、渐进式私教）
- `misc/`: 低频辅助技能（如 Git 安全护栏），不默认随主插件分发
- `in-progress/`: 实验性 Beta 技能，本地软链接可用，不进入主插件清单
- `deprecated/`: 已淘汰的纯 Web / TypeScript 专属旧技能

凡位于 `engineering/` 或 `productivity/`（即**主推分桶**）中的技能，必须同时满足以下四项一致性要求：

1. 出现在顶层 `README.md` 的技能索引中（链接到对应的 `SKILL.md`，并按 **User-invoked** 与 **Model-invoked** 分组）。
2. 出现在对应分桶 `skills/<bucket>/README.md` 中。
3. 列入 `.claude-plugin/plugin.json` 的 `skills` 数组。
4. 在 `docs/<bucket>/<skill-name>.md` 拥有对应的说明文档页。

非主推分桶（`misc/`、`in-progress/`、`deprecated/`）中的技能严禁出现在顶层 `README.md` 参考索引或 `.claude-plugin/plugin.json` 中。

## 调用模式同步

每个 `SKILL.md` 必须明确属于以下两种模式之一（详见 [.agents/invocation.md](./.agents/invocation.md)）：

- **用户主动调用（User-invoked）**: `SKILL.md` frontmatter 设置 `disable-model-invocation: true`，同时 `agents/openai.yaml` 设置 `policy.allow_implicit_invocation: false`。职责是编排流程。
- **模型可自动调用（Model-invoked）**: 省略 `disable-model-invocation` 与 `policy` 字段，在 `description` 中写明清晰的触发场景（如渲染材质、资产校验、掉帧诊断、深模块设计）。职责是承载可复用的专业纪律。

[`ask-ta`](./skills/engineering/ask-ta/SKILL.md) 是整个技能集的工作流路由器。每当新增、重命名、移除或调整任何用户可达技能在工作流中的位置时，必须同步更新 `ask-ta/SKILL.md`。

## 本地链接与校验

- **Windows (PowerShell)**: 运行 `./scripts/link-skills.ps1`（`dev-only` 维护脚本，默认跳过冲突目录，传入 `-Force` 才备份后重链，可选 `-IncludeAgy` / `-IncludePi`），通过免管理员权限的 Directory Junction 将主用技能链接到 `~/.claude/skills` 与 `~/.agents/skills`。
- **macOS / Linux / Git Bash**: 运行 `./scripts/link-skills.sh` 创建符号链接。
- **仓库校验**: 修改任何技能或清单后，运行 `python3 scripts/check-repo.py`（依赖 Python 3 与 `PyYAML`，可先执行 `pip install pyyaml`；Windows 下若无 `python3` 可改用 `python scripts/check-repo.py`），也可运行 `npm run check-frontmatter` 与 `npm run check-plugin-version`。

注意：所有 `.md` 文件（除历史 `CHANGELOG.md` 与 `.changeset/`）禁止使用破折号（U+2014、U+2015、U+2E3A），统一使用冒号、括号、逗号或短横线连接；所有派发子智能体（Subagent）的技能都必须指示以全新的上下文窗口（fresh context window）启动。
