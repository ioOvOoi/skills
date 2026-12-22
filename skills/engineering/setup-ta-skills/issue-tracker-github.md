# 任务追踪器：GitHub Issues

本仓库的任务单与规格书托管在 GitHub Issues，统一通过 `gh` CLI 操作。

## 操作约定

- **创建 Issue**: `gh issue create --title "..." --body "..."`；多行正文推荐使用 `--body-file <path>`（Windows PowerShell 7 推荐先写入临时 UTF-8 文件如 `$env:TEMP\issue-body.md` 再传入；POSIX Bash 可使用 heredoc 或 `--body-file`）。
- **读取 Issue**: `gh issue view <number> --json number,title,body,labels,comments`。
- **列出 Issue**: `gh issue list --state open --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'`，配合 `--label` 过滤。
- **关联父子 Issue (Sub-issues)**: `gh issue create --parent <parent> ...` 或 `gh issue edit <parent> --add-sub-issue <child>`（`gh` 2.94+）。若未启用 Sub-issues，在子单正文首行写 `Part of #<parent>`。
- **阻塞依赖 (Blocking)**: 优先使用 GitHub 原生依赖边：`gh issue create --blocked-by <n>,<n> ...` 或 `gh issue edit <child> --add-blocked-by <blocker>`。不可用时退回子单正文顶部写 `Blocked by: #<n>, #<n>`。所有前置单关闭后该单解锁。
- **查询未关闭阻塞数**: `gh api repos/<owner>/<repo>/issues/<n> --jq .issue_dependencies_summary.blocked_by`（返回 `0` 表示可立即开工）。
- **评论 / 打标 / 关单**: `gh issue comment <number> --body "..."`、`gh issue edit <number> --add-label "..."` / `--remove-label "..."`，关单前先发评论再执行 `gh issue close <number>`。

仓库目标自动从当前克隆目录的 `git remote -v` 推断。**安全检查**：在会话首次创建 Issue 前，必须运行 `gh repo view --json nameWithOwner` 确认目标是你自己的业务仓库，严禁误发到技能模板上游仓库（如 `mattpocock/skills` 或 `ioOvOoi/skills` 技能仓本身，除非你当前正在维护技能仓）。

## PR 作为分诊入口

**PRs as a request surface: no.** _（若本仓库接受外部贡献 PR 并希望纳入 `/triage` 队列，可改为 `yes`。）_

## Wayfinder 开荒地图操作约定

- **Map 主单**: 创建带 `wayfinder:map` 标签的 Issue。
- **子决策单**: 作为 Map 的 Sub-issue 创建，打上 `wayfinder:<type>`（`research`/`prototype`/`grilling`/`task`）标签。
- **前沿查询**: 查询该 Map 下状态为 `open`、无指派人且 `blocked_by == 0` 的子单，按顺序取第一张。
- **认领**: `gh issue edit <n> --add-assignee @me`。
- **结单**: 评论写入决策结论 -> `gh issue close <n>` -> 在 Map 主单 `## Decisions so far` 下追加一行结论摘要与链接。
