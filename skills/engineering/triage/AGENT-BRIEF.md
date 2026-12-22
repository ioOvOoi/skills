# 编写 Agent Brief（Agent 交接简报）

Agent Brief 是在 issue 或 PR 转入 `ready-for-agent` 时发布的架构化评论，也是 AFK Agent 开工所依据的权威规格。原始正文和讨论串是背景上下文，Agent Brief 才是契约。

Brief 说明的是 **Agent 应该做什么**，同时覆盖两种入口：对 issue 而言是从零实现变更；对 PR 而言是在**现有 diff 上**收尾、补齐缺口并回应评审意见。两种情况共用同一套原则，下方 PR 范例演示了区别。

## 核心原则

### 持久性优于精确性（Durability over precision）

issue 可能在 `ready-for-agent` 状态停留数天甚至数周，期间代码库会继续演化。写法要确保即使文件被重命名、移动或重构，Brief 依然有效。

- **要**描述接口、类型与行为契约
- **要**点名 Agent 应查找或修改的具体类型名、函数签名或配置结构
- **不要**引用文件路径（文件路径会过期）
- **不要**引用行号
- **不要**假设当前实现结构不会变化

### 描述行为而非步骤（Behavioral, not procedural）

写清系统**应该做什么**，不要指挥 Agent **怎么写代码**。Agent 会重新探索代码库并自行作出实现决策。

- **好：** "`MaterialWetnessParams` 类型应支持可选的 `rainRipples` 字段，类型为 `RipplePreset`"
- **差：** "打开 `src/materials/wetness.ts`，在第 42 行加一个 `rainRipples` 字段"
- **好：** "当用户运行无参数校验命令时，应输出所有需要处理的资产异常摘要"
- **差：** "在主处理函数里加一个 `switch` 分支"

### 完整且可验证的验收标准（Complete acceptance criteria）

Agent 需要明确知道何时算做完。每条验收标准都必须具体、可测试、可独立核验。

- **好：** "运行 `asset-validator --check-lod` 会列出所有缺失 LOD 链或最低级面数超过预算的静态网格"
- **差：** "LOD 校验应该正常工作"

### 显式划定范围边界（Explicit scope boundaries）

明确写出什么不在本次范围内，防止 Agent 过度发挥或顺手改动相邻特性。

## 模板

```markdown
## Agent Brief

**Category:** bug / enhancement
**Summary:** 一句话概括需要完成的事情

**Current behavior:**
描述现状。对于 bug 是损坏的行为；对于 enhancement 是本次能力构建于其上的现状；对于 PR 是现有 diff 的状态与缺口。

**Desired behavior:**
描述完成后应呈现的行为，写清边界情况和报错条件。

**Key interfaces:**
- `TypeName`：需要变更之处及原因
- `functionName()` 返回类型：当前返回 vs 期望返回
- 配置结构：新增的配置项及其语义

**Acceptance criteria:**
- [ ] 具体且可验证的标准 1
- [ ] 具体且可验证的标准 2
- [ ] 具体且可验证的标准 3

**Out of scope:**
- 本次明确**不要**修改或处理的事项
- 看似相关但属于独立需求的功能
```

## 范例

### 好的 Agent Brief（Bug：UE5 材质湿润度）

```markdown
## Agent Brief

**Category:** bug
**Summary:** UE5 材质湿润度（Wetness）在孔隙度为 0 或高光表面下将粗糙度压至负值，导致金属与光滑塑料出现异常积水反光

**Current behavior:**
当材质湿润度层启用且表面 `Wetness` 参数趋近 1 时，粗糙度缩放逻辑直接用未夹紧的 `Porosity` 值扣减目标 `Roughness`，在低孔隙度（如清漆、裸金属）或 `Porosity = 0` 的材质实例上会把输出 `Roughness` 压到 0 以下，进而在渲染阶段出现死黑或闪烁的极亮高光，同时忽略了金属表面不应该发生“吸水变暗”的物理约束。

**Desired behavior:**
湿润度调制后的最终 `Roughness` 必须稳定夹紧在引擎安全下界（`>= 0.04`）与原值之间；当 `Metallic` 趋近 1 时，基色（BaseColor）吸水变暗系数应平滑衰减至 0，不再误压暗纯金属表面。`Porosity = 0` 的表面在启用湿润度时应仅保留薄水膜高光语义，不产生负值或 NaN。

**Key interfaces:**
- `WetnessLayerParams` 中的 `Porosity` 与 `Wetness` 字段：无需改字段签名，但消费它们的调制逻辑必须夹紧输出范围
- 负责计算湿润度下基色变暗系数（albedo darkening）和粗糙度重映射的共享材质契约函数

**Acceptance criteria:**
- [ ] `Porosity = 0` 且 `Wetness = 1` 时，输出 `Roughness` 不低于 `0.04` 且无 NaN/Inf
- [ ] `Metallic = 1` 的材质实例在 `Wetness = 0` 与 `Wetness = 1` 下基色亮度一致（无误压暗）
- [ ] 多孔石材/泥土（`Porosity = 0.8`）在 `Wetness = 1` 下仍保留正常的吸水变暗与粗糙度降低效果
- [ ] 在 Lookdev 校准场景的金属、塑料、石材三组球体上确认高光与明暗过渡正常

**Out of scope:**
- 修改湿润度雨滴涟漪法线动画频率
- 新增积水高度图遮罩或水洼边缘泡沫特性
```

### 好的 Agent Brief（Enhancement：Godot 校验器支持 LOD 检查）

```markdown
## Agent Brief

**Category:** enhancement
**Summary:** 为 Godot 资产校验器新增静态网格 LOD 链完整性与切换距离检查

**Current behavior:**
资产校验器目前仅检查贴图尺寸上限、命名规范与 Git LFS 追踪状态，不校验 `MeshInstance3D` 或导出静态网格的 LOD 层级。美术提交缺少远景 LOD 或切换距离倒挂的网格时，问题要等到大场景掉帧后才会暴露。

**Desired behavior:**
校验器应能按网格所属类别（从 `AssetValidationRule` 配置读取）核查每个受检网格的 LOD 层级数量、逐级减面比例与切换距离单调性；发现违规时返回结构化违规条目，标注网格标识、违规规则与实际/期望数值，供 CLI 与编辑器内校验面板统一消费。

**Key interfaces:**
- `AssetValidationRule`：新增可选的 LOD 检查配置（最小层数、目标减面比上限、距离单调开关）
- `ValidationResult` / 违规条目结构：复用现有结果契约，新增对应的规则码（如 `LOD_MISSING`、`LOD_DISTANCE_ORDER`）
- 校验器注册与汇总入口：按现有规则执行机制接入 LOD 检查

**Acceptance criteria:**
- [ ] 缺失必需 LOD 层级的静态网格被报告为 `LOD_MISSING`，并含实际层数与期望层数
- [ ] LOD 切换距离未严格递增的网格被报告为 `LOD_DISTANCE_ORDER`
- [ ] 符合规则或明确豁免（如标为英雄特写近景道具）的网格不触发告警
- [ ] 未配置 LOD 规则的类别保持原有校验行为不变

**Out of scope:**
- 在校验器内自动生成或重算 LOD 网格
- 运行时动态 LOD 偏移（LOD Bias）策略调整
```

### 好的 Agent Brief（PR：收尾现有 diff）

对于 PR，“Current behavior”描述的是当前 diff 的状态，Brief 要求 Agent 在已有改动上收尾或修复缺口，而不是推倒重来。

```markdown
## Agent Brief

**Category:** enhancement
**Summary:** 完成贡献者为 Godot 资产校验器 CLI 新增的 `--json` 输出参数

**Current behavior:**
该 PR 新增了 `--json` 参数，用于将资产校验结果序列化为 JSON。正常路径可以工作且 diff 符合项目命令结构。还剩两个缺口：报错路径仍输出纯文本而非 JSON，且该参数没有任何测试覆盖。

**Desired behavior:**
启用 `--json` 时，stdout 上的全部输出（含错误）均为合法 JSON，退出码与默认模式保持一致。未传 `--json` 时，原有可读文本输出保持一字不变。

**Key interfaces:**
- 命令错误处理路径在 `--json` 模式下应输出 `{ "error": string }`，替代纯文本报错
- 复用 PR 已新增的序列化函数，不要再引入第二套序列化实现

**Acceptance criteria:**
- [ ] `asset-validator --json` 在成功和失败场景下均输出合法 JSON
- [ ] 退出码与非 JSON 模式完全一致
- [ ] 至少有测试覆盖 `--json` 正常输出与 1 个报错场景
- [ ] 默认（非 JSON）输出逐字节保持不变

**Out of scope:**
- 为其他子命令新增 `--json` 参数
- 改动 PR 已定义的成功 JSON 负载字段结构
```

### 差的 Agent Brief（反例）

```markdown
## Agent Brief

**Summary:** 修一下湿润度 bug

**What to do:**
材质湿润度那个地方坏了，去看主文件改一下。
大概在第 150 行附近的函数有问题。

**Files to change:**
- Shaders/Wetness/WetnessBlend.ush (line 150)
- Content/Materials/M_Env_Master.uasset (line 42)
```

这段反例之所以差，是因为：
- 缺少 `Category`
- 描述含糊（“湿润度那个地方坏了”）
- 引用了会随重构或重命名过期的文件路径和行号
- 没有验收标准
- 没有范围边界
- 没有区分当前行为与期望行为
