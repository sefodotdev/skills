# Routing matrix

| Task | Route | Required output | Implementation gate |
|---|---|---|---|
| Clear XS/S | Orchestrator → executor | Minimal plan/acceptance criteria | Direct execution may proceed if low-risk and branch/workspace safe |
| XS/S but high-risk | Orchestrator → focused investigation → executor | Blast radius, compatibility/safety checks | Required risk approvals and verification |
| M with material uncertainty | Orchestrator → planner | Decision-complete short plan/spec | User approval when scope/behavior materially unresolved |
| M, clear and bounded | Orchestrator → executor (planner consult optional) | Issue/acceptance criteria | No unnecessary spec/ticket graph |
| L / multi-session | Orchestrator → planner child → spec + ticket graph → user approval → executor child | Durable spec, dependencies, approval record | **Blocked until all L gates pass** |
| Huge/foggy destination | Planner uses Matt `wayfinder`, then `to-spec` | Wayfinder map, settled route, spec | User approval before execution tickets/implementation |
| Production change | Appropriate route + production overlay | Blast radius, rollback, monitoring, independent review | Explicit approvals for destructive/production actions |
| Learning request | Orchestrator → Matt `teach` | Teaching session/workspace | No implementation unless separately requested |

## Planning selection

- Existing repo with unresolved product/domain requirements: Matt `grill-with-docs`.
- Huge/foggy destination: Matt `wayfinder`.
- Settled decisions: Matt `to-spec`.
- Multi-session/workstream breakdown: Matt `to-tickets`.
- Concrete design uncertainty: Matt `prototype`.
- External factual uncertainty: Matt `research`.
- Module boundary: Pstack `architect`; alternatives materially differ → `arena` if compatible with live T3 capabilities.
- Unclear impact: Pstack `blast-radius`.

## Execution selection

- One approved issue: Matt `implement`.
- Approved multi-ticket graph: Matt `implement-spec`; it owns the graph.
- Unclear bug cause: Matt `diagnosing-bugs`.
- Substantive work: Matt `code-review` independent review.
- PR preparation: Matt `pr`.

## Avoid

- Wayfinder for a small, clear change.
- Formal spec/ticket graph for every XS/S task.
- Treating a checklist as delegation.
- Running planner/executor in parent context and claiming child-thread isolation.
- Running Pstack `swarm` or `poteto-mode` around Matt `implement-spec`.
- Parallel writers without isolated worktrees and explicit file ownership.
