---
name: to-tickets
description: "将技术美术规格书、计划或当前讨论拆解为一组带阻塞依赖边的“曳光弹（Tracer Bullet）”垂直切片任务单，并发布到配置的任务追踪器（本地 .scratch/ 单文件或 GitHub/GitLab 原生依赖 Issue）。"
disable-model-invocation: true
---

# To TA Tickets (技术美术垂直切片拆单)

把一份规格书或方案拆解为可逐单独立交付、带明确**阻塞依赖边（Blocking Edges）**的**曳光弹（Tracer Bullet）垂直切片任务单**。

若尚未配置任务追踪器，提示用户先运行 `/setup-ta-skills`。

## 执行流程

### 1. 读取上下文与工程现状

读取当前对话或用户传入的规格书全文；若尚未浏览相关代码/Shader 目录，先结合 `GLOSSARY.md`、`docs/adr/` 与 `docs/agents/ta-stack.md` 摸清现状，寻找能“先让改动变容易，再做容易的改动”的前置预重构（Prefactoring）机会。

### 2. 起草技术美术垂直切片（Tracer Bullets）

<vertical-slice-rules>

- **垂直贯通，拒绝水平切层**：每一张切片单必须打通一条虽窄但**端到端完整可跑、肉眼或命令行可立即验收**的通路（例如：切片 01 就打通“1 个样本 FBX 从 DCC 导出 -> 导入引擎生成 1 个基础材质实例 -> 在 Lookdev Gym 里看到正确法线与 ORM 响应”，切片 02 再叠加“潮湿积水层与顶点色遮罩”，切片 03 再加“资产自动化校验门禁”）。**严禁**拆成“单 1：写完所有 10 个底层 `.ush` 数学函数；单 2：连完所有母材质；单 3：最后才进场景试看”这种到最后一刻才发现空间全反了的水平切层！
- **单窗口容量**：每张单的体量必须能在一个全新的单次 Agent 上下文窗口内从容做完并验证。
- **二进制资产互斥原则**：若两张单准备并行开发（如未来交给 `/implement-spec`），绝不能让两张并行的无依赖单同时修改同一个二进制 `.uasset` / `.umap` 或同一个巨型 `.tscn` 场景！触碰同一二进制/共享场景资产的任务单必须用阻塞边串行化，或按独立子模块（`.ush` / `.gdshaderinc` / 独立 Python 模块）解耦。

</vertical-slice-rules>

**大规模资产迁移例外（Expand-Contract 扩缩迁移）**：
当遇到全工程横切面重构（例如重命名母材质核心参数或迁移 300 个材质实例 / `.tres` 资源，一改旧名全工程材质瞬间掉参），不要硬塞进垂直切片，改拆为三步扩缩链：
1. **Expand（扩展兼容）**：保留旧参数/旧接口不删，并排新增新参数/新解析路径（或写入 UE `CoreRedirects` / 兼容读取分支），保持全工程零报错；
2. **Migrate（分批迁移）**：按目录或生态区拆成若干迁移批处理任务单（依赖 Expand 单），用自动化脚本批量刷新资产并跑 `asset-validation` 核验；
3. **Contract（收缩清理）**：待所有批次全部完成后，最后一张单（被所有 Migrate 单阻塞）安全移除旧兼容分支。

若连单个 Migrate 批次也无法单独保持 CI 或资产校验全绿，保留同一套 Expand -> Migrate -> Contract 顺序，改为让各批次共享同一条集成分支，并由所有 Migrate 单共同阻塞最后一张集成与总验收单（仅在该单承诺全绿）。

### 3. 向用户展示拆单草案并微调

按编号列出每张任务单的 **标题**、**前置阻塞单（Blocked by）** 与 **端到端可验收交付物**，请用户确认粒度是否合适、依赖边是否精简准确、有无需要合并或再拆分的单，迭代至用户拍板。

### 4. 发布到任务追踪器

- **本地 `.scratch/` 模式**：在 `.scratch/<feature-slug>/issues/<NN>-<slug>.md` 下按依赖顺序（无阻塞单在前）**每张单独立生成一个文件**（严禁合并进单个大文件），状态设为 `ready-for-agent`，使用下方 `<local-ticket-template>` 模板。
- **GitHub / GitLab 等在线追踪器**：按依赖顺序逐单创建，优先挂载为父规格单的子单（Sub-issue）并写入原生 `blocked-by` 依赖边，打上 `ready-for-agent` 标签，使用下方 `<issue-template>` 模板。当追踪器已设置原生 `blocked-by` 边时，**省略**正文里的 `Blocked by` 段落，避免与原生边重复。

<local-ticket-template>

# <NN>: <Ticket title>

**What to build:** 从使用者或管线下游视角描述本单打通的端到端行为，而不是按层罗列实现步骤。

**Blocked by:** 阻塞本单的前置任务单编号与标题，或写 `None (can start immediately)`。

**Status:** ready-for-agent

- [ ] 验收标准 1
- [ ] 验收标准 2

</local-ticket-template>

<issue-template>

## Parent (optional)

父规格单标题及其追踪器引用编号。

## What to build

从使用者或管线下游视角描述本单打通的端到端行为，而不是按层罗列实现步骤。

## Acceptance criteria

- [ ] 验收标准 1
- [ ] 验收标准 2

## Blocked by

- 列出所有阻塞本单的前置任务单引用，或写 `None (can start immediately)`。当已通过平台设置原生 `blocked-by` 依赖边时，省略整个 `Blocked by` 段落。

</issue-template>

注意：不要关闭或篡改父规格单；描述中聚焦行为契约、参数/预算要求与验收判据，避免写死极易过期的具体文件路径、行号或代码片段。例外：若前期 `/prototype` 原型产出的核心片段（状态机、着色公式、schema 或数据结构形态）比纯文字更精确，仅将最浓缩的决策部分内联到对应决策处并简短注明源自原型（不要贴完整演示脚本）。
