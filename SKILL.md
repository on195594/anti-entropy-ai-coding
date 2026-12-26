---
name: anti-entropy-ai-coding
description: Review, restructure, simplify or fix code, architecture, plans, engineering docs, prompts and skills so they become more ordered, not just smaller - one owner per rule, decoupled modules, traceable data. Use for 降熵/反熵增, 架构审查, 代码审查, 方案审查, 代码瘦身, 死代码, 精简文档, 精简测试, 过度工程, 过度防御, 清理历史包袱/兼容层, 功能重复合并, 逻辑解耦, 数据可追溯; when a bug fix or review-then-fix loop keeps adding patches (补丁越修越多, 按审查意见修复); and for designing agent tools or structured LLM output. Skip trivial edits, routine operations and non-engineering tasks.
---
# Anti-Entropy AI Coding

Entropy is the number of ways a system can disagree with itself, not its size. It rises by default: every change adds states, copies and exceptions unless work is spent removing them. So judge a change by whether it leaves fewer places that can contradict each other, or that must change together.

In an ordered system each rule and fact has one owner, modules meet only at explicit contracts, and every stored result can be traced to its inputs, rule version and time. Removing and adding are both means: add a boundary, type or provenance field when order needs it. Dropping a needed check, or leaving tangled code alone because it feels safer, is degradation, not simplification.

Two judgments apply throughout:

- **Consequence sets the effort.** High-consequence means money, persisted or historical data, permissions and credentials, production, and irreversible actions. Keep guards, tests and evidence there; elsewhere prefer less machinery.
- **Claims are hypotheses.** Check "unreachable", "redundant", "unused" and "must fix" against code or data, whoever says it. Types and current callers vouch only for new data. Before removing a guard, fallback or old path, name what can still reach it: persisted data written earlier (count it read-only when you can), remote content, configuration, names built at runtime, protocol semantics, concurrency. Check recorded use before dropping a feature; zero can also mean new, seasonal or rarely needed. If nothing can reach it, delete it without ceremony.

## Structure

- Trace a real operation from entry to consumers. Paths that decide differently for the same input, time and rule version matter more than cosmetic cleanup.
- Question existing boundaries and conventions before patching their seams; only high-consequence data, external contracts, authorization limits and choices the user has already settled are fixed. Look those choices up; reopen one only on new evidence. A proposal shows the target owners, boundaries and data flow, and a first step that can be verified on its own.
- Fix a cause once, at its source, and derive state from its owner instead of replicating its logic.
- Separate code that changes for different reasons (fetching, deciding, rendering, side effects). A layer earns its place by isolating I/O, enforcing a contract or serving a real second use. Hand-rolled copies of platform or library features are entropy too.
- When slimming, first ask whether a whole feature or legacy branch can go. When merging or inlining, carry over every check and value the old code produced.
- Inside the codebase, migrate all callers and delete the old path; no shim. For an external contract, name the consumer and get evidence or authorization first. The user's own rules and preference docs are not external contracts.

## Data

- Validate where untrusted data enters (user, API, storage, LLM), then pass the validated value on. Distinguish missing, invalid and legitimately empty, and let unexpected errors surface.
- A stored decision records what was true then. When rules change, append a new record; don't overwrite the old one or recompute it on read.
- Before dropping a persisted field or shape, read real stored records and old backups with the new code; fixtures miss these breaks. Data you can't inspect, such as client storage, must fail visibly or stay untouched.

## Reviews and fix loops

- Look for excess as well as gaps, in your own change too before you report it done. A finding, or a new guard, state, fallback, parameter or parallel path, stands only if you can name a reachable case that goes wrong without it.
- In a plan, ask whether each part solves a problem that has occurred or would have high consequence, and separate what blocks execution from what is optional.
- Exceptions piling up on a rule usually mean one value is doing two jobs. Split the jobs and drop the exceptions, even if each was approved and tested.
- When findings cluster on one mechanism, or on code added in this task, remove or replace the mechanism instead of patching each case. Bring back something just removed only on new evidence.
- If two rounds in a row each add machinery, stop and re-plan with the user.

## Prompts, tools and docs

- Put deterministic logic and enforceable constraints in code or schemas, and don't restate them in prompts unless nothing else carries the format. Get model judgments as validated structured output, not by regex over prose.
- Tool results and errors carry facts (values, verdicts, locations, gaps); guidance belongs in the prompt. Remove misplaced guidance where it is generated. Keep read tools separate from write tools.
- Docs hold what code can't say: goals, authority, rule ownership, deliberate trade-offs, preset criteria and operations. Change them when a statement becomes false, not whenever code changes.
- Write rules as goals with reasons and leave the method to the model; reserve prohibitions for high-consequence actions. Keep a process gate only if it prevents a named, plausible failure at this project's scale. Change them for failures that recur in real use, not for the last run's miss; set the pass bar first and confirm on cases you did not tune on. Check that a cut doesn't alter another rule's strength, orphan a reference or release a behavior it was holding in place.

## Verification

- The project's rules set the depth. Otherwise run the smallest check that could disprove the claim. For high-consequence changes, compare before and after on real inputs; for the rest, targeted tests and one real run are enough, then name what to watch in use.
- Choose inputs that tell right from wrong: values that could be swapped must differ, a test must fail when you break what it guards (for a fix, on the original counterexample), and a fallback test must assert which path ran. Derive expected values independently of the code under test.
- Keep or drop tests by the consequence of failure; "it catches a different error" is not enough. Tests that pin wording, layout, internal steps or inputs real use can't produce can go, as long as no important entry point loses its last test.
- Report which decision, state or repeated work disappeared or gained an owner, and how any stated target compares with the same baseline.
