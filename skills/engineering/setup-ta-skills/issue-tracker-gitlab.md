# 任务追踪器：GitLab Issues

本仓库的任务单与规格书托管在 GitLab Issues，统一通过 `glab` CLI 操作（公司自建 GitLab 常见于中型以上游戏研发团队）。

## 操作约定

- **创建 Issue**: `glab issue create --title "..." --description "..."`。
- **读取 Issue**: `glab issue view <number> --comments`（结构化读取加 `-F json`）。
- **列出 Issue**: `glab issue list -O json` 配合 `--label` 过滤。
- **评论 (Note)**: `glab issue note <number> --message "..."`。
- **打标 / 去标**: `glab issue update <number> --label "..."` / `--unlabel "..."`。
- **关单**: 先通过 `glab issue note` 写明结论，再运行 `glab issue close <number>`。
- **合并请求 (MR)**: 使用 `glab mr create`、`glab mr view`、`glab mr diff`、`glab mr note create`，合并请求描述遵循 `pr` 技能模板。

## MR 作为分诊入口

**MRs as a request surface: no.** _（如需将外部 MR 纳入 `/triage`，改为 `yes`。）_

## Wayfinder 开荒地图操作约定

- **Map 主单**: `glab issue create --label wayfinder:map`。
- **子决策单**: 正文首行写 `Part of #<map>`，使用 `--linked-issues <map> --link-type relates_to` 关联，并打上 `wayfinder:<type>` 标签。
- **阻塞依赖**: 发送快捷指令评论 `glab issue note <child> --message "/blocked_by #<blocker>"`（若免费版不支持原生阻塞边，则在描述顶部写 `Blocked by: #<n>`）。
- **认领与结单**: `glab issue update <n> --assignee @me` 认领；评论结论后 `glab issue close <n>` 并更新 Map 的 `## Decisions so far`。
