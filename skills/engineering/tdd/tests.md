# 技术美术好测试与坏测试对照

## 好测试：面向公共接口与真实业务语义

测试名称直接陈述**什么输入下必须达成什么管线契约**，不关心内部用了正则还是字符串切分，使用独立字面量作为期望真值。

### Python 管线 / 资产校验内核示例（UE / Blender / Houdini 通用）

```python
# GOOD: 通过纯校验接口测试可观测的资产门禁行为，不依赖打开沉重的编辑器 GUI
def test_orm_texture_with_srgb_enabled_is_flagged_as_error():
    meta = TextureMeta(
        path="/Game/Env/Rocks/T_CliffRock_ORM",
        width=2048,
        height=2048,
        srgb=True,
        compression="TC_Masks",
    )
    issues = validate_texture(meta)
    orm_srgb = [i for i in issues if i.rule_id == "TEX-SRGB-ORM"]
    assert len(orm_srgb) == 1
    assert orm_srgb[0].severity == "ERROR"
```

### Godot 4 Headless / GDScript 几何与资源管线示例

```gdscript
# GOOD: 使用已知手算真值检验程序化网格/UV包围盒生成行为，重构内部三角化算法不会破坏测试
func test_ribbon_mesh_generates_normalized_uv_along_total_arc_length() -> void:
    var points := PackedVector3Array([
        Vector3(0.0, 0.0, 0.0),
        Vector3(0.0, 0.0, 2.0),
        Vector3(0.0, 0.0, 6.0),
    ])
    var mesh_data := ProceduralRibbon.build_strip(points, 1.0)
    # 总弧长 6m，第 2 个节点位于 2m 处，V 坐标必须精确落在 2.0 / 6.0 = 0.3333
    assert_almost_eq(mesh_data.uvs[2].y, 0.3333, 0.001)
```

## 坏测试：脆弱耦合与同义反复

### 反例 1：刺探内部调用细节（Implementation-coupled）

```python
# BAD: 断言内部调了哪个私有辅助函数及调用次数，一旦合并循环测试立刻无故报错
def test_batch_export_calls_internal_triangulate_helper(mocker):
    spy = mocker.spy(mesh_exporter, "_triangulate_ngons_internal")
    mesh_exporter.prepare_export_payload(sample_mesh)
    spy.assert_called_once()
```

### 反例 2：同义反复（Tautological）

```python
# BAD: 用和生产代码完全相同的公式算 expected，哪怕生产公式本身漏乘了屏幕宽高比也永远测不出来
def test_lod_screen_size_curve():
    ratios = [compute_lod_screen_size(0.75, i) for i in range(4)]
    expected = [0.75 ** i for i in range(4)]  # 照抄实现代码！
    assert ratios == expected

# GOOD: 使用技术规格书敲定的独立手算基准值作为真值
def test_lod_screen_size_follows_agreed_halving_thresholds():
    assert compute_lod_thresholds(lod_count=4) == [1.0, 0.5, 0.25, 0.125]
```
