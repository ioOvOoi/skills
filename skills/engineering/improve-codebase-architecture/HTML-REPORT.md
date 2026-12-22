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
  - **Before / After 并排图示**：混合使用 Mermaid 依赖流图、**接口/实现体量剖面图（Mass Diagram：浅模块接口框与实现框一样宽，深模块窄接口框压在厚实现框之上）**以及层级折叠剖面图，避免每张图千篇一律。
  - **痛点 / 方案 / 收益**：全部一句话或极短要点，严格使用 `codebase-design` 词汇（模块、接口、深度、接缝、适配器、杠杆率、局部性）与项目 `GLOSSARY.md` 术语。
  - **ADR 冲突提示**（若触及既有 ADR）：用琥珀色提示条单行标出。
