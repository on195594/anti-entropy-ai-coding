---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

v1 的 parseOrder() 兼容 shim 只在仓库内部用，rg 查过所有调用方都已迁到 parseOrderV2()，没有对外导出，配置、CLI 和持久化数据也都不引用它。直接删掉，还是先标 deprecated 留一个版本？
