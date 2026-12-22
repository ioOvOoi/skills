# 领域文档规范 (Domain Docs)

工程技能在探索代码库、Shader 库与工具管线时，按以下规则读取并遵守项目的领域词汇与架构决策。

## 探索前必读

- 仓库根目录的 **`GLOSSARY.md`**；或者
- 若根目录存在 **`GLOSSARY-MAP.md`**（多上下文工程，例如 `Rendering`、`DCC-Pipeline`、`Tech-Anim` 分治），先读地图再读与当前任务相关的子目录 `GLOSSARY.md`。
- **`docs/adr/`**：阅读与你即将改动的模块相关的架构决策记录（ADR）。在多上下文工程中，同时检查对应子目录下的 `docs/adr/`。
- **`docs/agents/ta-stack.md`**：确认当前引擎、命令行无头入口与二进制资产安全红线。

若 `GLOSSARY.md` 或 `docs/adr/` 尚不存在，**静默继续工作**，不要报错，也不要为了凑形式提前创建空模板。当 `/domain-modeling`（经由 `/grill-with-docs` 或 `/improve-codebase-architecture` 触发）真正敲定项目专属术语或高逆转成本决策时，再按需懒加载创建。

## 目录结构

单上下文仓库（绝大多数游戏 Demo、插件库或独立 TA 工具仓）：

```
/
├── GLOSSARY.md
├── docs/
│   ├── adr/
│   │   ├── 0001-orm-channel-packing-contract.md
│   │   └── 0002-custom-primitive-data-over-mid.md
│   └── agents/
│       ├── ta-stack.md
│       ├── issue-tracker.md
│       └── domain.md
└── Content/ 或 res:// 或 Plugins/
```

多上下文仓库（根目录存在 `GLOSSARY-MAP.md`，常见于大型跨 DCC + 引擎一体化仓库）：

```
/
├── GLOSSARY-MAP.md
├── docs/adr/                          <- 全局跨管线决策
├── Plugins/TA_Rendering/
│   ├── GLOSSARY.md
│   └── docs/adr/                      <- 渲染与材质专属决策
└── Tools/DCC_Exporter/
    ├── GLOSSARY.md
    └── docs/adr/                      <- DCC 导出管线专属决策
```

## 严格使用术语表词汇

无论是在规格书标题、Shader 参数分组、校验器报错文案、重构提案还是任务单中，一律使用 `GLOSSARY.md` 钦定的标准术语，不得漂移到标记为 `_Avoid_` 的禁用同义词。

如果发现某个反复出现的核心概念不在 `GLOSSARY.md` 中，说明要么你在自造项目不用的词（请收敛），要么发现了真实的术语缺口（记下来交由 `/domain-modeling` 补齐）。

## 显式标注 ADR 冲突

如果某项优化建议与现有 ADR 抵触，绝不能静默推翻，必须显式指出：

> _与 ADR-0002（禁用运行时 MID 改用 Custom Primitive Data）冲突，但值得重新评估，原因是……_
