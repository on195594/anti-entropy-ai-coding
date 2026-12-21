---
name: anti-entropy-ai-coding
description: Review, simplify or fix code, architecture, engineering docs, prompts and skills without adding entropy. Use for 降熵/反熵增, 架构审查, 代码审查, 代码瘦身, 精简测试, 过度工程, 过度防御, 兼容层清理, 清理历史包袱; when a bug fix or review-then-fix loop keeps adding patches (补丁越修越多, 按审查意见修复); and for designing agent tools or structured LLM output. Skip trivial edits, routine operations and non-engineering tasks.
---
# Anti-Entropy AI Coding

Reduce the number of places that decide the same thing. Fewer lines help only if the system becomes easier to change correctly. Follow user instructions and project rules, including how to verify and whether to commit, push or deploy.

Treat "unreachable", "redundant" and "must fix" as hypotheses, whether they come from a subagent, a reviewer or your own audit. Checking code or data first is cheaper than the regressions such claims cause when acted on blindly.

## Work at the requested scale

- **Review:** stay read-only unless asked to fix. Rank findings by impact; give trigger, observed impact, location and smallest remedy. Label unverified risks. Report the findings that change a decision, not an inventory.
- **Architecture and proposals:** trace a representative operation from real entry points through decisions, writes and consumers. Where paths disagree, compare the same input, time and rule version; conflicting decisions outrank cosmetic cleanup. Name the module that should own each rule. For borrowed designs, read the primary source and rank items by observed usage. Drop single-use layers while drafting, not after review. Show the simpler target and the first independently verifiable change.
- **Implementation:** separate intended changes from behavior to preserve; state scope and non-goals briefly before multi-file or irreversible changes. Read until you can name the entry points to change, then make the smallest verifiable change. If constraints pull in different directions, land that change and report the trade-off instead of comparing options at length. Fix the cause once at its source rather than filtering again downstream; update callers, types, tests, fixtures and docs together. Preserve unrelated work; skip unrelated refactors, unjustified dependencies and unsolicited summary files. Don't pass off stubs as done.
- **Bug fixes and review findings:** reproduce the symptom first and keep the diff proportional to it. Weigh each finding against the original goal and its severity. If findings cluster on one mechanism, or target code added in this task, remove or replace that mechanism instead of patching each case. Re-adding something you just removed needs new evidence, not only a reviewer's concern. If two consecutive fix rounds each add new machinery, stop and re-plan with the user.

## Decide what can disappear

- **Rules and state:** derive flags and client state from the authoritative source instead of replicating its logic (e.g. server ordering or offsets) to save a request. Measure before adding a cache or claiming a speedup. Don't merge different meanings: a frozen decision records what was true then, not what today's rules would decide.
- **Guards and validation:** validate at trust boundaries (user, API, storage, LLM) with the project's validator; distinguish missing, invalid and legitimately empty. Before removing a guard or fallback, name what can still reach it: persisted or historical data, remote content, protocol semantics, environment and config, concurrency and timeouts. Types and current callers prove only that new data is safe; for values none of these can reach, callers and types are enough. Reuse a validated snapshot in memory; verify again on storage read or after relevant mutation. Keep permission, credential, integrity, idempotency, production, destructive test-harness and irreversible-action safeguards, and keep standard parsers instead of substring or regex shortcuts.
- **Compatibility:** trace consumers beyond imports (exports, config, CLI, environment, reflection, persisted data). Before breaking a third-party or uncertain contract, name the consumer and get authorization or evidence that it no longer depends on it. The user's own rules and preference docs are not external contracts; change them as the user intends. Before dropping a persisted shape, count real data read-only when you can. Data you can't inspect (client storage, exports) must fail visibly or stay untouched, never be silently deleted. For internal changes, migrate all callers and remove the old path rather than adding a shim.
- **Abstractions:** reuse existing types, helpers and platform capabilities first. A wrapper earns its place by isolating I/O or enforcing a contract, even with one caller; otherwise require a real second use. When inlining or merging, carry over every check and value it produced. When slimming, delete the lowest-value feature or legacy branch before optimizing it. Remove dead branches, silent fallbacks and unjustified suppressions when in scope; let unexpected errors surface.

## Tools, prompts and instructions

When designing or trimming agent tools, structured LLM outputs, prompts, engineering docs, process gates, or skills, read [references/tools-prompts-and-instructions.md](references/tools-prompts-and-instructions.md).

## Verify the claim

- Start with the smallest check that could disprove the claim. For non-trivial refactors, compare outputs, failures and side effects before and after on representative inputs, including an edge case. For fixes, show the new test fails on the original counterexample. Derive expected values independently of the code under test; type checks alone won't catch two valid values swapped.
- Test observable contracts, not call order or source text. Extend existing cases and real fixtures before adding scaffolding or fabricated data; keep new tests short. Before dropping a test, name it, the regression it catches and the remaining coverage. Explain any corrected expectation rather than loosening checks to pass.
- Exercise the real entry point for wiring changes. Before calling a multi-file cleanup done, review your own diff for removed guards, concurrency changes and contract breaks.
- Report concisely: outcome first, then changed paths, checks and results, and remaining gaps. For cleanup, say which decision, state or repeated work disappeared. Measure targets against the same baseline; for qualitative targets such as "大幅", compare with your audit estimate and explain the gap instead of gaming counts. Stop when further cleanup has no demonstrated benefit.
