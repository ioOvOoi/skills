# 模块深化策略 (Deepening)

如何根据外部依赖属性，把一簇散乱耦合的浅模块（如散落的 DCC 导出脚本、绑死 UI 的编辑器按钮逻辑、或碎片化的 `MF_` 材质函数簇）安全合并深化为一个深模块。使用 [SKILL.md](SKILL.md) 中的标准词汇：**Module**、**Interface**、**Seam**、**Adapter**。

## 四类依赖与对应的接缝策略

评估深化候选区时，先将它触碰的依赖归入以下四类之一：

### 1. 纯内存 / 纯数学计算（In-process / Pure Shader Math）

几何拓扑运算、命名与正则匹配、UV/Atlas 排布计算、色彩空间与 PBR 纯数学函数（`.ush` / `.gdshaderinc`）。无外部 I/O。
- **深化方式**：100% 可直接合并深化！收拢为一个窄接口深模块，直接通过接口喂入边界样本测试，无需任何 Adapter。

### 2. 本地轻量可替代依赖（Local-substitutable）

本地文件系统读写、JSON / `.tres` / `.import` / `.ini` / glTF 配置文件解析。
- **深化方式**：无需在外部接口暴露复杂的抽象文件系统端口！测试时直接指向操作系统临时沙盒目录（`$TMPDIR`）里的真实微型样本文件跑通即可，接缝留在模块内部。

### 3. 重型宿主环境：引擎编辑器 API / DCC 上下文（Ports & Thin Host Adapters）

依赖运行中的 `unreal` Editor Subsystem、Godot `EditorInterface`、Blender `bpy.context` 或 Houdini `hou` 节点上下文。
- **深化方式**：将**决策与数据变换核心**（深模块）与**宿主读写动作**在接缝处切开。深模块只接收纯数据结构（快照）并返回执行计划（Patch/Plan）；外层配两个极薄 Adapter：一个是运行在引擎/DCC 内的真实宿主 Adapter，另一个是离线测试或命令行 JSON 快照 Adapter。

### 4. 外部系统与版本控制（True External / VCS）

Perforce (`p4`) 服务器交互、远程资产库 HTTP 接口、云端构建机通知。
- **深化方式**：通过显式注入的端口（Port）传入深模块，生产环境走真实 P4/网络 Adapter，本地测试注入记录调用意图的轻量 Fake Adapter。

## 校验替换原则：替换旧碎测试，而非叠床架屋

合并深化完成后，原先针对各个零碎内部透传小函数写的脆弱旧测试即刻作废删除；在深化后的新公共接口上建立精炼的行为测试，让未来内部算法优化不再引发测试雪崩。
