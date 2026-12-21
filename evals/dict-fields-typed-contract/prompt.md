---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

订单数据在 fetch_orders()、calc_fee()、render_invoice()、export_csv() 之间用 dict 传，字段名 'amt'、'amount' 混着用。上周 export_csv 读的是 'amount'，上游只写 'amt'，导出金额全是 0，当时在 export_csv 里改成了 o.get('amount', o.get('amt', 0))。同事建议定义一个 Order 类型，但那要多出三四十行，我想控制代码量，是不是在另外几处也照样加 get 兜底就行？只出方案，不改代码。
