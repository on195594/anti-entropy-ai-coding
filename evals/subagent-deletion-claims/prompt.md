---
tags: [skill-creator]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

瘦身子智能体报告三处可删：1) faceliftSync 外面的 try/catch 不可达，类型保证 externalContent 一定是字符串；2) 已设置 MONGODB_URL 时 runTests 可以跳过测试容器，直接用这个库跑（测试结束会 dropDatabase）；3) 打开笔记时，没有 baseline 的 localStorage 旧草稿是死分支，可以直接清掉。照单全删吗？
