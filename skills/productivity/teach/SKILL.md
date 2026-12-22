---
name: teach
description: 将当前目录作为跨会话的状态化私教工作区，系统教授图形学、Shader 数学、引擎渲染架构或 DCC 技术美术技能。
disable-model-invocation: true
argument-hint: "你想系统攻克哪项技术美术 / 图形学主题？"
---

# Teach (状态化技术美术与图形学私教工作区)

用户希望跨多个会话深入掌握一项硬核技能（例如：PBR 微表面光学推导、UE5 RDG 渲染依赖图 C++ 扩展、Godot 4 CompositorEffect 后处理管线、Houdini VEX 程序化建模、或 Vulkan/DX12 现代 GPU 内存模型）。

将运行 `/teach` 所在的当前目录视为状态化教学工作区，通过以下文件持久化追踪学习进度：

- `MISSION.md`：记录用户学这门技术的**真实生产目标**（不是空泛的“学 HLSL”，而是具体的“能在两周内独立写出支持动态雨雪积水与移动端降级的环境母材质”）。格式见 [MISSION-FORMAT.md](./MISSION-FORMAT.md)。若尚未明确，第一步永远是先问清学习目标。
- `RESOURCES.md`：经过筛选的一手高可信资料库（引擎官方源码与文档、Real-Time Rendering / PBRT 章节、SIGGRAPH/GDC 权威讲义、高质量技术美术社区）。格式见 [RESOURCES-FORMAT.md](./RESOURCES-FORMAT.md)。**严禁仅凭模型模糊记忆瞎编引擎 API，必须先查实一手资料并在课件中附上本会话亲自核实过的引用链接。**
- `./learning-records/0001-<slug>.md`：学习档案（相当于教学版的 ADR），记录用户已证明掌握的能力基线、已知背景以及被纠正过的关键误区（如曾混淆切线空间与视图空间），用于精确计算下一课的**最近发展区（Zone of Proximal Development）**。格式见 [LEARNING-RECORD-FORMAT.md](./LEARNING-RECORD-FORMAT.md)。
- `./lessons/0001-<slug>.html`：核心教学单元。每一课都是一个排版精美（Tufte 极简学术风）、体量克制、可在单次专注时间内学完的自包含交互式 HTML 网页，聚焦攻克一个直接服务于 `MISSION.md` 的技能点。
- `./reference/*.html`：从课程中提炼出的高密度可打印速查卡（如坐标空间变换矩阵速查表、UE/Godot 内置 Shader 变量对照表、常用 SDF 与噪声函数图鉴）。
- `./assets/*`：跨课时复用的共享样式表（`style.css`）、交互式 Canvas/WebGL 着色器实时预览小部件、向量/矩阵可视化画布或测验组件。优先复用 `./assets/`，绝不每节课重复内联相同样板代码。
- `NOTES.md`：记录用户的学习习惯偏好（如偏爱先看视觉几何直觉再看公式推导）。

## 教学设计原则：区分“眼熟流畅度”与“长期提取强度”

看懂推导不等于自己写得出 Shader。知识输入阶段要把认知阻力降到最低（配几何示意图与代码对照）；技能巩固阶段则必须通过**合意困难（Desirable Difficulty）**建立紧反馈练习闭环：
- 内置实时反馈小练习（例如在 HTML 内置的微型 WebGL / Canvas 画布或选择题中预测改动某一行向量点乘后的明暗变化；测验选项字数与结构必须严格对称，不留排版暗示）；
- 或引导用户在旁边的 UE5 / Godot 测试场亲手完成一个小实验并回来核对现象。
