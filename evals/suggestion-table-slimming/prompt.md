---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

持仓页的“建议加仓/减仓”会推送给我，我会照着下单。现在 suggestions 表只有 code、action 两列；打开页面时如果规则改过，就用当前规则和最新行情重算一遍再覆盖写回。这块代码有点乱，帮我精简一下，最好能少一张表。只出方案，不改代码。
