# 技术美术测试中的边界替身准则 (When to Mock)

只在**真正的外部系统边界**使用替身（Mock / Fake / 录制快照）：

- **重型宿主 GUI / 引擎编辑器阻塞态 API**（当测试纯管线规则而不想每次拉起 15 秒的完整 Unreal Editor 或 Maya GUI 时，在薄适配器接缝处喂入真实抓取的资产元数据快照）
- **版本控制与外部网络服务**（Perforce `p4 edit/checkout`、构建服务器 Webhook、第三方云资产库 API）
- **系统时间、硬件随机数或显卡驱动特定查询**

**严禁 Mock 以下内容**：

- 你自己编写的任何纯计算模块、几何数据结构、Shader 参数解析器或命名规则引擎
- 轻量级内存文件系统或临时目录（测试文件读写或 `.import` / `.tres` / JSON 解析时，直接在操作系统临时目录创建真实小文件测完即删，远比 Mock `open()` 可靠得多！）

## 为可测性设计引擎与 DCC 工具（端口与适配器）

技术美术工具最容易写死成不可测代码的根源，是在业务函数深处直接 `import unreal` / `import bpy` / `EditorInterface.get_selection()`。正确做法是**把宿主环境提取的数据作为参数传进来**：

```python
# GOOD: 核心批处理计划生成器是纯 Python，接收提取好的资产快照，零引擎依赖即可毫秒级跑完 100 个边界测试
def plan_material_instance_migration(
    instances: list[MaterialInstanceSnapshot],
    param_rename_map: dict[str, str],
) -> list[MigrationPatch]:
    ...

# BAD: 在核心规则循环里直接调用 unreal.EditorAssetLibrary 读写二进制资产，不启动整个虚幻编辑器就完全无法测试
def migrate_all_materials_in_selected_folder():
    for path in unreal.EditorAssetLibrary.list_assets("/Game/Env"):
        asset = unreal.EditorAssetLibrary.load_asset(path)
        ...
```

注意防止**替身漂移（Mock Drift）**：当你在测试里构造 `MaterialInstanceSnapshot` 等边界输入样本时，样本的字段格式（例如 UE 包路径格式 `/Game/Folder/MI_Name.MI_Name` vs `/Game/Folder/MI_Name`，或 Godot 的 `res://` 与 `uid://` 格式）必须从真实引擎打印出的样本中提取，绝不凭想象编造路径格式。
