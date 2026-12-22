# 分诊标签映射表 (Triage Labels)

技能内部统一使用五种标准分诊状态角色。下表将其映射为当前项目任务追踪器中的实际标签名：

| 技能标准角色 | 本项目追踪器标签 | 含义 |
| --- | --- | --- |
| `needs-triage` | `needs-triage` | 待技术美术 / 维护者评估分类与可行性 |
| `needs-info` | `needs-info` | 等待提单美术师或策划补充复现资产、截图或引擎日志 |
| `ready-for-agent` | `ready-for-agent` | 规格与验收标准已明确，可交由 Agent 独立执行 |
| `ready-for-human` | `ready-for-human` | 需人工亲自处理（如纯主观美术微调、无 API 的二进制编辑器操作） |
| `wontfix` | `wontfix` | 不予处理或超出当前渲染/管线边界 |

如果你的团队在 Jira / GitLab / GitHub 中已有现成标签（例如用 `TA:待确认` 对应 `needs-triage`），直接修改“本项目追踪器标签”一列即可。
