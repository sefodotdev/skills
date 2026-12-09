---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads."
disable-model-invocation: true
---

# Guard the Context Window

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress.

**Pattern:**
- **Size phases and cap scope.** Limit files per phase, set turn budgets, account for mechanism costs.
- **Route bulk away.** Send large outputs or independent investigations to a subagent; return a concise summary and only the details needed for the next decision.
- **Read narrowly.** Prefer relevant ranges, targeted searches, or summaries over loading whole files. Expand only when the needed context is unclear.
- **Bound fan-out.** Cap concurrent subagents to the smallest useful number and assign distinct questions or file ownership.
- **Stop and delegate.** When the next read would add raw volume faster than useful evidence, or a task can proceed independently, stop reading and delegate with a focused prompt and required output format.
