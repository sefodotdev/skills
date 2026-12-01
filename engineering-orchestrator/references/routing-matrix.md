# Lifecycle and workflow routing

## 1. Greenfield

An empty repo is a lifecycle signal, not an automatic Wayfinder trigger.

### Small, clear project
Use `grill-with-docs` if requirements need shaping, then implement or write a concise spec. No Wayfinder map is needed when the route fits in one session.

### Large, foggy project
Use Matt `wayfinder` when the destination and route cannot fit in one agent session. Wayfinder creates a shared map issue and decision tickets. It resolves decisions, not build tickets. Once the route is clear, hand off to `to-spec`, then `to-tickets`, then implementation.

Wayfinder's map and decision tickets use only `wayfinder:*` labels. Do not apply ordinary size/risk/type/status labels to them.

### Prototype/research
Use `prototype` for a question best answered by a runnable artifact or UI/behavior demonstration. Use `research` for external facts or documentation. Use `handoff` when moving a prototype or side task to a separate context/directory.

## 2. Active development

1. Read the issue/request and inspect the current implementation.
2. Understand the existing behavior using Pstack `how`; use `why` when the reason behind a design matters.
3. Check project glossary and ADRs.
4. Classify size/risk/uncertainty.
5. Grill only unresolved product or behavior questions.
6. Use `blast-radius` for uncertain impacts and `architect` for meaningful module/interface boundaries.
7. Use a short plan for S, focused spec for M when valuable, full spec/tickets for L.
8. Implement on a task branch and verify.

Do not restart or rewrite a partially implemented feature merely because a new spec is created. Determine what is already complete and what remains.

## 3. Production

Treat production status as a stricter policy overlay, not a size.

1. Reproduce the issue or establish the requested behavior.
2. Inspect recent changes and relevant logs/metrics when available.
3. Run blast-radius analysis.
4. Check backward compatibility, data safety, security, observability, and rollback.
5. For difficult bugs, use Matt `diagnosing-bugs`: establish a tight executable reproduction before theorizing.
6. Use a hotfix branch for urgent fixes; still create issue and PR.
7. Require relevant automated checks and independent review.
8. Stop before production deployment, destructive data operations, or merge to protected branch unless explicitly approved.

## 4. Main Matt flow

When requirements need an interview in a repo, use `grill-with-docs`. It delegates to Matt `grilling` and `domain-modeling`, and records durable domain decisions.

After decisions are settled:
- `to-spec` synthesizes; it does not interview again.
- `to-tickets` creates tracer-bullet vertical slices and blocking edges.
- Ask the user to approve ticket granularity and blocking relationships.
- For one ticket at a time, use `implement` in a fresh context.
- For the whole task graph, use `implement-spec`, which owns its integration branch, per-ticket implementer worktrees, merging, and final code review.

Do not invoke `implement-spec` and a separate custom swarm to build the same graph.

## 5. Codebase health

Use `improve-codebase-architecture` as a periodic maintenance workflow or when a bug exposes missing seams. It identifies deepening opportunities; it is not a mandatory preflight for every change.

Use `retro` after a meaningful build, especially when the workflow went sideways. Use Pstack `reflect` or `correct` only when a durable agent/process lesson exists.
