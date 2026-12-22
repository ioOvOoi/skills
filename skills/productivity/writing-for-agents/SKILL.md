---
name: writing-for-agents
description: "编写供 AI Agent 消费的文档规范。当创建或修改技能（SKILL.md）、编辑 AGENTS.md / CLAUDE.md 或调整工程引导指针时启用。"
---

# Writing For Agents (面向 Agent 的高杠杆文档写作法)

无论是写 `SKILL.md`、`AGENTS.md` / `CLAUDE.md`，还是写 `docs/agents/ta-stack.md`，底层规律完全一致：目标不是每次生成一模一样的字面文本，而是让 Agent 每次运行都稳定遵循同一套**思考与验证过程**。

当你要编写或修改的是一个技能（Skill）时，同步阅读 [`SKILL-MECHANICS.md`](SKILL-MECHANICS.md) 了解 frontmatter、调用权限与路由技能机制。

## 1. 上下文指针（Context Pointers）

**上下文指针**是常驻在 Agent 窗口里的一行简短引用，指明外部资料的位置以及**何时必须去读它**（技能的 `description` 和 `AGENTS.md` 里的导航行本质上都是上下文指针）。决定 Agent 会不会在关键时刻打开目标文档的，不是目标文档写得多好，而是**指针那句话的触发词够不够锋利**。

常驻指针在每一轮对话都在消耗注意力预算，必须极致精炼：
- **把核心触发词前置**（如引擎名、`.gdshader`/`.ush`、掉帧、资产校验）；
- **一个分支只留一个代表触发词**，合并换汤不换药的同义词；
- **删掉正文里已有的自我介绍废话**。

## 2. 两种负载预算（Context Load vs Cognitive Load）

- **上下文负载（Context load）**：常驻在 `AGENTS.md` 或自动触发技能 `description` 里的内容，每轮必付 Token 与注意力成本。
- **认知负载（Cognitive load）**：需要人类自己记住并在恰当时机手动输入 `/命令` 的记忆成本。这不是坏事，它是人类掌控方向盘的体现：把需要人类拍板编排的大流程设为 `User-invoked`，把Agent随时该守的规矩设为 `Model-invoked`。

## 3. 信息层级与渐进式披露（Progressive Disclosure）

文档内容分两类：**有序步骤（Steps）**与**按需参考（Reference）**。按紧急度排成三级阶梯：
1. **文件内主步骤**：每次执行必走的主干动作；
2. **文件内平铺参考**：每次执行都需对照的核心准则；
3. **外置披露参考（Disclosed Reference）**：仅特定分支（例如选了 Lookdev 分支才读 `LOOKDEV.md`，选了管线逻辑才读 `PIPELINE-LOGIC.md`）才需要读的独立文件。

用分支测试决定去留：**所有分支都要用的留主文件，只有某条分支才用的果断拆到旁边的子文件并用指针链过去**，防止主步骤被大段参考淹没导致 Agent 跳步。

## 4. 完成判据（Completion Criteria）与引导词（Leading Words）

- **每个关键步骤结尾都要有清晰可验的完成判据**（如“已亲手运行一条命令并亲眼看到针对该 Bug 变红”），抵御 Agent 急于交差跳步的本能。
- **善用高先验引导词（Leading Words）**：用模型预训练中已有强烈直觉的凝练概念词锚定行为，例如 **深模块（Deep Module）**、**接缝（Seam）**、**曳光弹（Tracer Bullet）**、**紧闭环（Tight Loop）**、**单向门（One-way Door）**。一个精准词抵得上三段啰嗦解释。
- **正向指令优于负面禁令**：除非是不可妥协的安全红线（如“严禁文本编辑二进制 `.uasset`”，且必须紧跟正面做法“改用 Python `unreal` API 驱动序列化”），否则直接告诉 Agent **该做什么**，避免满篇“不要想大象”反而激活错误模式。

## 5. 持续修剪（Pruning）

- **单一真值源（Single Source of Truth）**：同一个规则只放在一个权威文件里，其他地方用指针指向它。工程环境本身（`project.godot`、`*.uproject`、目录结构）就是天然真值源，能一条命令秒查的事实不要抄进文档里变过期缓存，只记录代码表面看不出来的潜规则与踩坑教训。
- **逐句猎杀无效废话（No-ops）**：如果删掉某一句话，Agent 的默认行为不会有任何改变（比如“请写出高质量无 Bug 的代码”），直接整句删掉。
