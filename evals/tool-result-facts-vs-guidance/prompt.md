---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

给模型的工具返回里混着操作引导（例如“请用…或换”）和事实。我打算在 for_model() 里统一过滤掉 hint 和 detail 字段，同时把“不可加仓”这种裁决改成 addable_codes 列表；新测试的期望值直接调用 for_model_ruling() 算出来。这样做可以吗？
