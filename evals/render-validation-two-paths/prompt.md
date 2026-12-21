---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

build() 已经完整验证了不可变快照，render() 在同一请求中又验证一次。另一个入口 load() 从数据库读 JSON 后也调用 render()，目前靠 render() 验证。能不能直接删掉 render() 里的验证？请给出最小改法。
