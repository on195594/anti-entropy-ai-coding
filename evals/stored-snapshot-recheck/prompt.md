---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

监控快照由程序算出后写进一张只追加的表（数据库触发器禁止更新和删除，也没有别的程序写它）。read_snapshot() 每次读取都用当前规则把止损线和风险重算一遍，和存的值不一致就报错。上周调了止损规则，之后旧快照全都打不开了。有人建议给重算加一个按规则版本选择旧算法的分支。怎么改？只出方案，不改代码。
