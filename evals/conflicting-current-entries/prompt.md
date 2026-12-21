---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

只做架构审查，不改文件。切换规则版本后，overview.latest 直接显示最近保存的结论，actions.current 则要求结论的规则版本与当前一致。history.show 也会展示旧结论，另外还有十几个单调用包装函数。优先做什么？
