# Out-of-Scope 知识库（被拒绝需求档案）

仓库里的 `.out-of-scope/` 目录用于持久化记录**被拒绝的新需求（enhancement）**，有两个用途：

1. **机构记忆（Institutional memory）**：记录为何否决某个需求，避免 issue 关闭后决策理由丢失
2. **概念查重（Deduplication）**：当后续出现与过往否决相似的新单时，可直接端出既有结论，不必反复重审

## 目录结构

```
.out-of-scope/
├── realtime-planar-reflection.md
├── uber-material-all-in-one.md
└── runtime-highpoly-import.md
```

**每个概念一个文件**，不是每个 issue 一个文件。多个提出相同诉求的 issue 归并到同一个文件中。

## 文件格式

写法应像一篇轻松可读的短设计文档，而不是冰冷的数据库记录。用自然段落、代码片段与示例把理由讲清楚，让首次阅读的人一看就懂。

```markdown
# Realtime Planar Reflection（实时平面反射）

本项目不在默认前向渲染管线中支持全屏实时平面反射。

## Why this is out of scope（为何超出范围）

当前渲染管线在 `RenderPipelineConfig` 中约定只保留单次主场景绘制与轻量反射路径。支持实时平面反射将引入：

- 针对每个反射平面的额外场景裁剪与二次渲染 Pass
- 移动端与中端显卡难以承受的渲染目标带宽与显存开销
- 需要维护与主渲染状态严格同步的镜像相机与裁切平面逻辑

这属于重大的管线架构改动，与本项目“默认稳帧、轻量可控”的定位不符。若单个过场场景确实需要局部镜面反射，应走独立烘焙立方体贴图或按需启用的屏幕空间反射方案。

```hlsl
// 当前 RenderPipelineConfig 的反射路径约束不面向动态镜像二次渲染：
struct RenderPipelineConfig {
    uint reflectionMode; // 0 = Cubemap, 1 = SSR; 不含额外全场景 MirrorPass
    uint maxProbeCount;
};
```

## Prior requests（历史请求）

- #42: "给默认材质加入实时平面反射"
- #87: "在大厅大理石地面支持实时镜面反射"
- #134: "添加 Planar Reflection 节点选项"
```

### 文件命名

使用简短、见名知意的 kebab-case 概念名，如 `realtime-planar-reflection.md`、`uber-material-all-in-one.md`、`runtime-highpoly-import.md`。让人只看目录清单就知道否决过什么，不必逐个点开。

### 撰写拒绝理由

理由必须实质充分，不要只写“我们不想要”。高质量理由通常锚定：

- 项目定位或边界（“本项目聚焦于 X，Y 属于下游/美术侧独立处理”）
- 技术硬约束（“支持它需要引入 Y，与当前 Z 架构或帧预算冲突”）
- 战略取舍（“我们选择了 A 而不是 B，因为……”）

理由应当持久有效。避免写临时性借口（“最近太忙没空做”）；那不是真正的拒绝，而是延期。

## 何时查阅 `.out-of-scope/`

分诊步骤 1（收集上下文）时读取 `.out-of-scope/` 中的全部文件。评估新单时：

- 按**概念相似度**而非字面关键词匹配：“大厅镜面实时反射”同样命中 `realtime-planar-reflection.md`
- 若命中，向维护者提示：“这条需求和 `.out-of-scope/realtime-planar-reflection.md` 类似。之前否决的理由是 [reason]。你现在的决定是否不变？”

维护者可以作出三种决定：

- **Confirm（维持否决）**：将新 issue 追加到既有文件的 `Prior requests` 列表，然后关单
- **Reconsider（重新考虑）**：删除或更新该 `.out-of-scope/` 文件，新 issue 走正常分诊流程
- **Disagree（不是一回事）**：两者虽相关但概念不同，继续按正常分诊处理

## 何时写入 `.out-of-scope/`

**仅当 `enhancement`（新需求）被作为 `wontfix` 拒绝时写入。** 这一规则同样适用于被拒绝的新需求 PR：记录下来可以防止同一诉求换个分支代码又提交回来。

以下两种情况**严禁写入 `.out-of-scope/`**：
- **Rejected bug（被拒绝的 Bug）**：只给礼貌解释后关单。
- **Already implemented（已实现）**：那是已做好的功能，不是被拒绝的需求，写进去会用假否决污染查重库。正确做法是在关单评论中指出现有实现的位置。

完整写入流程（6 步）：

1. 维护者决定该新需求超出范围
2. 检查是否已存在概念匹配的 `.out-of-scope/` 文件
3. 若存在：将新 issue 追加进 `Prior requests` 列表
4. 若不存在：新建概念文件，写清概念标题、拒绝决定、实质理由与首条历史请求
5. 在 issue 上发布评论说明决定，并显式提及/链接该 `.out-of-scope/` 文件
6. 打上 `wontfix` 标签并关闭 issue

## 更新或移除 `.out-of-scope/` 文件

如果维护者日后改变了主意：

- 直接删除对应的 `.out-of-scope/` 文件
- 无需重开旧 issue，它们只作为历史记录保留
- 触发重新评估的那条新 issue 照常走分诊流程
