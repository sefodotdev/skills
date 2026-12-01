# T3 Code and context management

T3 Code is the control plane around provider harnesses. The active provider (Codex here) supplies the coding behavior; T3 supplies threads, delegation, provider/model selection, and worktree binding. Read T3's injected orchestration instructions and current capabilities at task start. Upstream docs can change; never assume a tool or argument exists merely because a prior version documented it.

## Select the mechanism

1. No delegation for routine XS/S work.
2. Use the provider-native subagent tool for same-provider work when it needs no separate checkout or special provider settings, if T3's live instructions say so.
3. Use T3's `delegate_task` when a different provider/model, T3-specific options, or an isolated worktree is required and the tool is available. Query capabilities first when the live interface provides that operation. Do not invent provider/model identifiers.
4. A separate top-level T3 thread is not a subagent. Create one only when the user requests it or durable independent work is genuinely needed.

Current upstream T3 Orchestrator V2 documentation describes `delegate_task` as creating a T3-owned child thread. The child receives only the supplied task and optional role instruction, not parent conversation history. It supports role, target provider/model, mode, runtime mode, interaction mode, and timeout fields in documented versions. Verify the live schema before using any of these. A wait timeout does not necessarily cancel the child; check durable task status and cancel explicitly when appropriate.

## Context and ownership

Main thread retains user goal, constraints, product decisions, classification, accepted architecture, spec/ticket graph, integration and final acceptance. Children receive self-contained prompts and return concise evidence, not large raw transcripts.

| Role | Permission / scope |
|---|---|
| Investigator | Read-only; maps code, tests, dependencies and docs |
| Architect | Read-only; compares options, does not make user product decisions |
| Implementer | Owns one ticket and bounded files; one isolated worktree if parallel |
| Reviewer | Independent; reads issue/spec, standards, actual diff and tests |
| Verifier | Runs exact checks against exact commit/worktree and reports output |

## Parallelism

- Prefer parallel read-only investigation/review before parallel writes.
- Every pair of concurrent writers must have isolated worktrees and non-overlapping file ownership.
- Never let two agents edit the same file, shared generated artifact, lockfile, migration sequence, or branch concurrently.
- Parent owns integration and resolves conflicts.
- If Matt `implement-spec` is selected, it is the sole coordinator for that ticket graph. Do not add Pstack `swarm`, a custom swarm, or a second T3 graph coordinator.

## Self-contained handoff contract

```markdown
# Task
One clear objective.

# User goal
The outcome the user asked for.

# Context
Only relevant domain/repository context.

# Source of truth
Issue/spec/ADR/glossary and exact relevant paths.

# Scope and ownership
What this child may inspect/change; list owned files/modules.

# Constraints
Compatibility, style, security, data, architecture and non-goals.

# Acceptance criteria
Observable conditions.

# Verification
Exact commands/checks and expected evidence.

# Report
PASS / ISSUES / BLOCKED; findings with evidence; files changed; checks actually run; decisions; risks/questions; branch/worktree/commit reference.
```

Do not send secrets, unnecessary user data, or the entire parent transcript. Give the minimum context required to do the task correctly.
