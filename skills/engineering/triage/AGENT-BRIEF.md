# 编写高耐久度的 Agent Brief

当任务单转入 `ready-for-agent` 时，附上结构化的 `## Agent Brief` 作为后续执行 Agent 的权威契约。

## 四条核心原则

1. **耐久重于行号（Durability over precision）**：描述模块名、材质参数契约、函数签名与输入输出行为，**不要写死具体行号或易变动的临时文件路径**。
2. **重行为契约与预算，轻过程指手画脚（Behavioral, not procedural）**：写清期望达成的外部行为、引擎兼容性与 GPU/资产预算，让执行 Agent 现场探索最新代码决定具体写法。
3. **可独立核验的验收清单（Complete acceptance criteria）**：每条打勾项都必须能通过无头命令、校验脚本或明确的测试场指标判定通过与否。
4. **明确划出禁区（Explicit out of scope）**：防止执行 Agent 顺手乱改顶层母材质其他分支或破坏二进制资产。

## 模板

```markdown
## Agent Brief

**Category:** bug / enhancement
**Summary:** 一句话概括要解决的技术美术问题

**Current behavior:**
当前表现（Bug 的错误画面/报错信息/掉帧现状，或新特性所基于的管线现状）。

**Desired behavior:**
完成后应达成的精确行为、美术参数表现、边缘情况处理及性能预算约束。

**Key interfaces & contracts:**
- 涉及的公共接口、Shader Include / 母材质参数组契约或校验器规则 ID
- 引擎与资产安全约束（参考 `docs/agents/ta-stack.md`）

**Acceptance criteria:**
- [ ] 具体可核验判据 1（如：无头校验命令对非 4 倍数尺寸的 BC7 贴图返回 `TEX-ALIGN-01` 错误并退出码非 0）
- [ ] 具体可核验判据 2（如：新增风场开关为连续强度标量，不新增任何 StaticSwitchParameter）

**Out of scope:**
- 本单明确不触碰的相邻模块或历史资产全量重导
```
