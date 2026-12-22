# 技术美术架构巡检 HTML 报告规范

报告为写入系统临时目录的单文件静态 HTML，仅引用 Tailwind CDN 与 Mermaid ESM CDN，清爽杂志编辑风（Editorial Style），图重于文，让技术美术一眼看清耦合泄漏与深化前后的结构反差。

## HTML 骨架

```html
<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8" />
    <title>TA 架构深化巡检报告 - {{repo name}}</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "loose" });
    </script>
    <style>
      .seam { stroke-dasharray: 4 4; }
      .leak { stroke: #dc2626; }
      .deep { background: linear-gradient(135deg, #0f172a, #1e293b); }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-5xl mx-auto px-6 py-12 space-y-12">
      <header>...</header>
      <section id="candidates" class="space-y-10">...</section>
      <section id="top-recommendation">...</section>
    </main>
  </body>
</html>
```

## 卡片与图示规范

- **页眉**：工程名称、引擎栈标签、日期与极简图例（实线框 = 模块，虚线 = 接缝 Seam，红色箭头 = 耦合/参数泄漏，深色厚框 = 深化后的深模块）。不写冗长开场白，直接进候选卡片。
- **候选卡片 (`<article>`)**：
  - **标题**：动词开头直指动作（如“收拢地表湿度着色计算并隐藏底层数学参数”或“将网格导入批处理内核从 EditorUtilityWidget 面板剥离”）。
  - **徽章行**：推荐强度（`强烈推荐` 翠绿、`值得探索` 琥珀色、`远期备选` 灰蓝）+ 依赖类别标签（`纯计算/Shader Math`、`本地文件可测`、`宿主编辑器适配器`、`外部系统/VCS`）。
  - **Before / After 并排图示**：根据候选结构选用下方五类图示模板并混搭使用，避免每张图千篇一律。
  - **痛点 / 方案 / 收益**：全部一句话或极短要点，严格使用 `codebase-design` 词汇与项目 `GLOSSARY.md` 术语。
  - **ADR 冲突提示**（仅当真实摩擦大到值得重审该 ADR 时标注）：用琥珀色提示条单行标出。

## 五类图示模板

### 1. Mermaid 依赖与泄漏流图

适用于“A 调 B 调 C 且存在跨接缝泄漏”或“修改前 6 次往返 -> 修改后 1 次调用”的图结构。用 `classDef leak` 把泄漏节点或边界标红，把深化后的模块标深色。

```html
<div class="rounded-lg border border-slate-200 bg-white p-4">
  <pre class="mermaid">
    flowchart LR
      A[MaterialBuilder] --> B[ParamValidator]
      B --> C[AssetWriter]
      C -.leak.-> D[RawShaderParams]
      classDef leak stroke:#dc2626,stroke-width:2px;
      class C,D leak
  </pre>
</div>
```

### 2. 手绘框线与内联 SVG 箭头

当 Mermaid 自动排版不够精准，或需要让 After 图呈现“一个厚实深色深模块包裹淡化内部细节”的视觉重量时，使用带边框的 `<div>` 表示模块，在 `relative` 容器上叠加绝对定位的内联 SVG `<line>` 或 `<path>` 绘制箭头。

### 3. 纵剖层叠图（Cross-section）

适用于多层浅透传调用栈。堆叠水平条带（`h-12 border-l-4`）展示一次调用穿过的各层：Before 显示 6 条薄且空转的条带；After 折叠为 1 条厚实条带，标出收敛后的单一职责。

### 4. 接口/实现体量剖面图（Mass Diagram）

适用于“接口几乎和实现一样宽/高”的浅模块。每个模块画两个矩形（一个表示接口表面积，一个表示实现体量）：Before 的接口矩形几乎和实现矩形一样高（浅模块）；After 的接口矩形很矮、实现矩形很高（深模块）。

### 5. 调用树折叠图（Call-graph Collapse）

Before 用嵌套方框展示一棵细碎函数调用树；After 将同一棵树折叠进一个厚框，原先的内部调用以淡化样式留在框内。

## 视觉与克制规范

- 走杂志编辑风（Editorial），而非企业仪表盘：留白充足，标题可选衬线体（`font-serif` 搭配 stone/slate）。
- 克制配色：只保留 1 个主强调色（emerald 或 indigo），红色仅用于泄漏（leak），琥珀色仅用于警告（warning）。
- 控制图示高度约 `320px`，确保 Before / After 并排展示时无需频繁滚动。
- 图内模块标签统一使用 `text-xs uppercase tracking-wider`，呈示意图质感而非业务 UI。
- 页面仅允许 Tailwind CDN 与 Mermaid ESM CDN 两个脚本，其余保持纯静态，不写应用 JS 或额外交互。

## Top recommendation 卡片规格

报告末尾仅放**一张更大的卡片**：包含候选名称、一句话选择理由、指向该候选卡片的锚点链接。仅此而已，不再展开第二段论述。

## 术语与禁用词表

使用简洁直白的表述，但架构名词与动词必须严格取自 `codebase-design`：

- **必须精确使用**：`module`（模块）、`interface`（接口）、`implementation`（实现）、`depth`（深度）、`deep`（深）、`shallow`（浅）、`seam`（接缝）、`adapter`（适配器）、`leverage`（杠杆率）、`locality`（局部性）。
- **严禁混用替代**：不要用 `component` / `service` / `unit` 替代 `module`；不要用 `API` / `signature` 替代 `interface`；不要用 `boundary` 替代 `seam`；不要用 `layer` / `wrapper` 替代 `module`（特指模块时）。
- **Wins（收益）短句规范**：每条不超过 6 个英文词或极短中文短句，必须用术语点明收益（例如：“局部性：Bug 收敛进单一模块”、“杠杆率：1 个接口服务 N 处调用”、“接口收缩，实现吸收薄包装”）；**禁用** “easier to maintain” / “更容易维护”、“cleaner code” / “代码更整洁” 这类非术语空话。
- **禁语**：不做对冲铺垫，不写 “it's worth noting that…” / “值得注意的是……”；能列成要点就不用长段，能删掉的句子直接删。
