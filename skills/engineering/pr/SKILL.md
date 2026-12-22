---
name: pr
description: "撰写技术美术与游戏工程的 PR / MR 描述正文时使用。"
metadata:
  credits:
    skill: show-me
    author: Dex Horthy
    organisation: Humanlayer
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

# Technical Art PR / MR 模板

撰写 PR 或 GitLab MR 描述时采用以下精炼结构，砍掉一切客套废话，全文使用项目 `GLOSSARY.md` 中的标准术语：

```markdown
## Summary

<最小最直观的图示：Shader 数据流 / 管线步骤伪代码 / 插件目录树 / Mermaid 时序图 / 关键接口 diff>

## Evidence

- **Before:** <修改前的视口截图 / RenderDoc 截帧 / Shader Complexity 视图 / `stat gpu` 或 Profiler 耗时 / 失败的校验日志>
  **After:** <修改后的同机位视口截图 / RenderDoc / 指令采样数与帧耗时对比 / 通过的无头校验输出>

## Merge Danger

**Door:** <one-way（单向门）或 two-way（双向门）>

<可选：一句话解释原因，特别是是否涉及二进制重存、参数重命名或 UID 变更>

**Blast Radius:** <影响面简述，如：仅限独立编辑器工具 / 全项目地表材质实例 / 角色导出管线>

<可选：合入后需要美术或程序注意的后续动作，如是否需要重编 Shader 或更新 DCC 插件>
```

## 各板块核心要求

### 1. Summary（用结构图代替大段文字叙述）

挑选最能让人一秒看懂改动本质的最小视图（选一到两种即可，不要堆砌）：

- **Shader / 渲染阶段或算法变更** -> 用极简伪代码或通道数据流图展示（例如顶点阶段算了什么传给片元阶段、ORM 哪几个通道参与了计算）：

```text
vertex():
  world_normal -> varying v_up_mask (前移计算朝上积雪基础权重)
fragment():
  orm = texture(tex_orm)            # R=AO, G=Roughness, B=Metallic (Linear)
  blend = saturate(v_up_mask * snow_amount - height_noise)
  roughness = mix(orm.g, snow_roughness, blend)
```

- **DCC 至引擎资产管线流转** -> 用 Mermaid 流程图或调用树展示责任分界：

```mermaid
flowchart LR
    DCC["Blender Exporter"] -->|"manifest.json + .fbx"| Validator["TA Asset Validator (Headless)"]
    Validator -->|"Pass"| Importer["UE Material Instance Builder"]
```

- **插件 / Shader 库文件重构** -> 用浅层目录树或 `diff` 块展示职责与接口变化。当周围结构已存在、重点是“改了什么”时，按主题挑选最紧凑的 `diff` 模板：

  - **文件树 `diff`**：

  ```diff
   addons/ta_pipeline/
   ├── validators/
  +│   └── orm_srgb.py       # 拦截误开 sRGB 的 ORM 贴图
   ├── exporters/
  -└── importer.py
  +└── importer/
  +    ├── manifest.py
  +    └── material_builder.py
  ```

  - **调用树 `diff`**：

  ```diff
   export_asset
     collect_metadata
       read_texture_flags
  +    validate_orm_srgb
       write_manifest
  -  import_into_engine
  +  import_into_engine
  +    apply_material_preset
  ```

  - **状态 / 控制流 `diff`**：

  ```diff
   on_reimport(asset)
  -  rebuild_material_instance(asset)
  +  if manifest_unchanged(asset)
  +    return cached_result
  +  rebuild_material_instance(asset)
  +  invalidate_thumbnail_cache(asset)
  ```

- **何时展示完整目标块而非片段**：当大部分内容都是新建、省略上下文会隐藏归属关系或执行顺序，或评审者需要可直接复制的目标形态时，展示完整代码块而非 `diff` 片段。

每张图紧贴它所支撑的简短说明，只保留回答当前评审问题必需的调用、文件、参数、状态与接缝；选一两种最清晰的即可，不要全部堆上。

### 2. Evidence（证据等级：同机位视觉 + Profiler 数据为王）

- **S 级证据（渲染 / 材质 / VFX / 编辑器 UI 变更必选）**：Lookdev Gym 同机位同光照下的 **Before / After 视口截图**、Shader Complexity（着色器复杂度热力图）或 RenderDoc Pass 对比，并附上采样数/指令数/GPU 毫秒耗时变化。
- **A 级证据（管线工具 / 校验器 / 纯算法变更）**：无头命令行测试或 `asset-validation` 实际跑出的红绿对比输出。若某项引擎内视觉截图需人工补拍，在模板对应位置用醒目标记提醒作者贴图，绝不编造虚假帧率数字。

### 3. Merge Danger（单向门 vs 双向门评估）

在游戏工程里，这一点比 Web 项目生死攸关得多：
- **双向门（Two-way door，随时可安全 `git revert`）**：纯新增的独立 `.gdshader` / `.ush` 函数、不影响已有序列化的工具脚本修复、带默认回退值的新增可选材质参数。
- **单向门（One-way door，回滚代价极高，必须重点高亮！）**：
  - 批量重存了大量二进制 `.uasset` / `.umap`；
  - 重命名或删除了母材质已有参数、改了序列化属性类型却没配 `CoreRedirects`，或改动了 Godot `.tres` / `.tscn` 的 `uid://` 与外部资源路径（合入后一旦下游美术基于新资产继续制作，回滚会导致大面积材质掉参或场景断链）；
  - 改变了全项目约定的顶点色通道或贴图通道打包协议。
