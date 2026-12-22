## What it does

统一规范 Houdini (`hython` / VEX / HDA / VAT)、Blender (`blender -b` / `bpy.data` / Geometry Nodes)、ComfyUI（区分 `.ui.json` 与 `.api.json` 无头自动化、PBR 无缝平铺、Albedo 去光影、16-bit 高度图及 OpenGL/DirectX 法线绿通道手性转换）向 UE5 与 Godot 4 交付资产的跨软件接缝（Manifest JSON 契约）以及 Git + Git LFS 二进制防爆仓纪律。

## When to reach for it

输入 `/dcc-comfy-pipeline` 手动调用，或在编写 Houdini/Blender 脚本、HDA 接口、ComfyUI 纹理生成桥接工具、模型贴图导入导出及配置 `.gitattributes` / Git LFS 规则时由 Agent 自动加载。

## It's working if

- Blender 批处理脚本不再因为滥用 `bpy.ops` 在 `-b` 无头模式下报 `Context Poll` 崩溃，Houdini 几何运算自动下沉到 VEX 而非慢速 Python 逐点循环。
- ComfyUI 产出的贴图经过无缝接缝、线性 ORM 与法线手性（Godot Y+ vs UE5 Y-）校准后再入引擎，且 `.safetensors` 权重绝不混入 Git LFS。

## Where it fits

作为跨工具资产流转的底层专业纪律支撑 `implement`、`prototype`、`asset-validation` 与 `code-review`。全景路由请查阅 `ask-ta` (`skills/engineering/ask-ta/SKILL.md`)。
