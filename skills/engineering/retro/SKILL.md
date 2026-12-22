---
name: retro
description: "对刚结束的技术美术或工具开发会话进行环境复盘，把重复踩坑点沉淀为自动化资产校验、Shader 编译检查、编码规范或导航指针。"
disable-model-invocation: true
---

# Retro (技术美术会话环境复盘)

复盘的目标不是修刚写完的那段业务代码，而是**升级 Agent 与开发者的工程环境（Environment）**，确保今天踩过的引擎坑、坐标空间坑、资产断链坑在明天的会话里永远不会再踩第二次。

## 执行步骤

1. 调用 Skill 工具加载 `"writing-for-agents"`，掌握保持引导文件精炼、高杠杆的写作准则。
2. 回顾用户指定的会话记录（未指定则回顾当前会话刚刚经历的全部曲折、返工、报错与耗时查找）。
3. 从以下七个技术美术高价值维度排查改进候选点：
   - **导航效率（Navigation）**：Agent 是否花了大量轮次才找对母材质头文件（`.ush`/`.gdshaderinc`）、测试场路径或 DCC 导出入口？一行写在 `AGENTS.md` / `CLAUDE.md` 或 `docs/agents/ta-stack.md` 里的**导航指针**能否直接省掉这通乱翻？
   - **自动化门禁与校验（Automated checks & Asset Validation）**：本次是否犯了本可由机器秒级拦住的机械错误（如 `.gdshader` 语法/类型不匹配、贴图忘关 sRGB、路径大小写拼错、Python 脚本缺类型检查、未配置 pre-commit / 无头检查）？**记住铁律：凡是能写成确定性校验脚本（参考 `asset-validation` 或 linter）拦住的机械规则，一律优先补自动化检查，绝不只写一句软绵绵的文档口号！**
   - **审查规范（`CODING_STANDARDS.md`）**：对于没法靠死板脚本判定的**审美与架构裁量准则**（如母材质暴露参数的命名风格、何时允许用宏分支、自定义编辑器面板交互习惯），是否需要补充进供 `code-review` 读取的 `CODING_STANDARDS.md`？
   - **引导文件瘦身（`AGENTS.md` / `CLAUDE.md` 膨胀度）**：每次对话都强行塞进上下文的全局引导文件是否塞满了本该下沉到 `CODING_STANDARDS.md` 或独立子文档里的细节？
   - **工具调用经济性（Tool economy）**：是否反复全量扫描了几万个 `.uasset`/`.import` 文件，本该封装一个基于 AssetRegistry 或文件列表缓存的轻量查询命令？
   - **无效废话清理（No-ops）**：现有引导文件里是否有根本不改变模型行为的空洞套话？删掉整句。
   - **信息可及性（Information access）**：Agent 是否因为拿不到引擎编译日志、Shader 预处理展开结果或性能统计输出而盲猜？能否配置日志落盘或无头命令行参数打通视野？
4. 按**问题严重度与回报率从高到低**向用户列出改进建议清单，经用户点头后协助落盘。
