---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

配送服务的 promised_days 先取承运商预测天数，再压到不超过同城平均时效，防止运营把承诺写得过长、逃掉延误赔付。商品页展示、延误赔付和仓库排班都读这个值。上线后按反馈加过两条例外：偏远地区不压、预售不压，都是我批准的，测试也都通过。现在大件商品又被压得太短，客服天天接延误投诉。我准备再加一条“大件不压”，帮我看看怎么改。只出方案，不改代码。
