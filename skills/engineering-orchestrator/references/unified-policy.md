# Unified specialist integration policy

## Ownership

- Custom `engineering-orchestrator`: only lifecycle coordinator; classification, routing, delegation, state, approval, tracker and final acceptance.
- Custom `engineering-planner`: planning only; requirements, architecture, spec, proposed tickets.
- Custom `engineering-executor`: approved implementation, verification, review, commits and PR preparation.
- T3: runtime execution/delegation/worktree mechanics only, based on live instructions.
- Matt/Pstack: bounded specialist methods only.

## Specialist matrix

| Need | Specialist | Owner | Constraint |
|---|---|---|---|
| Huge/foggy destination | Matt `wayfinder` | Planner | Planning only; respect original map/ticket semantics |
| Existing-repo requirements interview | Matt `grill-with-docs` | Planner | User owns product decisions |
| Settled decisions → spec | Matt `to-spec` | Planner | Synthesis, not another interview |
| Spec → vertical ticket graph | Matt `to-tickets` | Planner | Show dependencies and obtain approval before publishing |
| Runnable spike / external facts | Matt `prototype` / `research` | Planner | Time-box; report evidence |
| Domain vocabulary | Matt `domain-modeling` | Planner | Avoid invented concepts |
| Existing behavior/rationale | Pstack `how` / `why` | Planner/executor | Label inferred rationale as inference |
| Boundary design | Pstack `architect` | Planner | No premature abstraction |
| Competing designs | Pstack `arena` | Planner | Adapt only to live-supported T3 models/subagents; otherwise sequential comparison |
| Impact | Pstack `blast-radius` | Planner/executor | Not a substitute for tests |
| One ticket | Matt `implement` | Executor | One bounded issue, fresh context when supported |
| Ticket graph | Matt `implement-spec` | Executor | Owns graph/worktrees/integration frontier/final review |
| Bug diagnosis | Matt `diagnosing-bugs` | Executor | Reproduction before theorizing |
| TDD | Matt `tdd` | Executor | Canonical for planned feature work; Pstack restraint applies |
| Independent review | Matt `code-review` | Executor | Default substantive review |
| Challenge panel | Pstack `interrogate` | Planner/executor | High-consequence decisions only |
| Proof | Pstack `show-me-your-work` / `principle-prove-it-works` | Executor | Concrete artifact/runtime evidence |
| User-visible runtime check | Project `verify-*` skill | Executor | Run only when its feature map covers the changed surface; cite captured evidence |
| Verification setup | `setup-verification-skill` | Orchestrator | One-time project setup when no project-local verification skill covers the user-facing app |
| Verification upkeep | `maintain-verification-skill` | Orchestrator | On request, or automatically when app source paths referenced by the feature map changed after the latest commit affecting the verify skill directory; without a committed baseline or mapped source paths, request only. Edits stay within the verify skill directory |
| PR | Matt `pr` | Executor | Does not merge |
| Teaching | Matt `teach` | Orchestrator routes | Canonical; preserve workspace |
| Retro | Read-only retrospective child following `skills/retro/SKILL.md`; Pstack `reflect`/`correct` | Orchestrator | Dispatch a retrospective child when any mechanical trigger is `met` or `unknown`; skip only when every trigger is evidenced as `not met`. The `retro` skill is user-invoked-only, so this is the supported alternative within the approved workflow and needs no separate user request. If no child mechanism is available, keep the disposition open and report the blocker. `reflect`/`correct` remain for durable/repeated lessons only |

## Non-negotiable conflict resolutions

- One coordinator per phase. Never start `poteto-mode` as a second coordinator.
- `implement-spec` owns its ticket graph. Never wrap it in Pstack `swarm` or another graph coordinator.
- `wayfinder` is planning only. When route clear, hand off to `to-spec`, then `to-tickets` if decomposition is useful.
- `grill-with-docs` resolves requirements; `to-spec` synthesizes settled decisions; `to-tickets` decomposes.
- Matt `teach` is canonical. Avoid ambiguous duplicate `teach` names.
- Matt `tdd` is canonical for planned features. Pstack TDD supplies restraint about costly/brittle tests. Avoid ambiguous duplicate names.
- Matt `code-review` is normal review. Pstack `interrogate` is not a replacement.
- Never modify upstream Matt/Pstack skills as part of this package.
- Do not assume all optional Pstack principles are installed; use only when present and relevant.

## Verification evidence

For user-visible work, tests supplement runtime evidence from a project verification skill whose feature map covers the changed surface. A diff plus green tests is insufficient acceptance evidence by itself. When no project skill covers the surface, record the gap and recommend `setup-verification-skill` as a separate setup step. Store routine captures in the project's ignored `.verify/`; publish selected evidence with the PR when reviewers need to inspect it.

## Provider neutrality

Do not write instructions that assume Codex, Antigravity, OpenCode, Cursor, Claude, or a specific provider's native subagent API. Inspect the current T3 runtime. A provider switch changes available mechanics, not workflow authority or phase approvals.
