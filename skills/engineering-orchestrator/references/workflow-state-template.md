# Engineering workflow state

> Durable handoff record for provider/thread changes. Keep this concise and factual. Update after every phase transition and before handing off context.

## Identity
- Task:
- Repository:
- Branch:
- Workflow slug:
- Started:
- Last updated:
- Coordinator thread/provider (only if known):

## Classification
- Size: XS / S / M / L
- Risk: low / medium / high / critical
- Uncertainty: low / medium / high
- Confidence:
- Evidence/rationale:

## Lifecycle
- Current phase: intake / audit / planning / awaiting-approval / publishing / execution / verification / PR / accepted / blocked
- Completed gates:
- Blocked gates:
- Next permitted action:

## Source of truth
- Spec path/link:
- ADRs/docs:
- Tracker guide:
- GitHub repository:
- Parent issue:
- Child issue IDs/URLs and dependencies:
- PR:

## Decisions and approval
- Settled decisions:
- Assumptions:
- Non-goals:
- User approval: pending / approved / revised / declined
- Approval evidence (date and exact user decision summary):

## Delegation ledger
| Role | Mechanism | Child/thread ID | Provider/model | Worktree/branch | Status | Artifact/result |
|---|---|---|---|---|---|---|

Use `active` only while the delegate is still working. Record a terminal outcome when it ends. A failed delegate's entry is not closed until its recovery or replacement outcome is recorded; record any replacement as its own row. Before changing the parent phase to `accepted`, reconcile this ledger with actual delegate state and confirm that no row is `active`. Parent phase and ledger statuses must agree with observed work.

## Nested child outcomes and retro disposition
Record every child started under a graph executor separately, including exploration, implementer, merger, review, and other child roles; record successful, failed, re-briefed/re-dispatched, out-of-slice, and under-verified outcomes even if work was later integrated, replaced, or discarded. Copy each child's role, identity/thread reference, brief or ticket reference, outcome, and verification status/evidence from the executor's per-child report. Evaluate every §5 trigger separately, recording `met`, `not met`, or `unknown` and its evidence. Use the report and diff for missing/contradictory evidence; dispatch/steering history for re-briefs or re-dispatches; the brief and diff for out-of-slice changes; and runtime/turn/token records compared with the assigned slice for disproportionate effort. Run retro when any trigger is `met` or `unknown`. `Not needed` requires all four triggers to be supported as `not met`. When retro ran, link its result. Never collapse nested children into an aggregate executor status.

| Child role | Child identity/thread | Brief/ticket reference | Outcome | Verification status and evidence | No evidence / report contradicts diff: evaluation + evidence | Re-brief / re-dispatch: evaluation + evidence | Out-of-slice changes: evaluation + evidence | Disproportionate effort: evaluation + evidence | Disposition (`ran` / `not needed`) | Retro result link (required when `ran`) |
|---|---|---|---|---|---|---|---|---|---|---|

Use one row per child role and identity. Example disposition: a child with all four triggers supported as `not met`—report and diff for evidence/contradiction and scope, dispatch history for re-brief/re-dispatch, and runtime/usage records compared with the brief for effort—is `not needed`. A child with any trigger `met` or `unknown` is `ran` and must include the retro result link. Do not use a blank or aggregate status as a terminal disposition.

## Workspace snapshot
- `git status` summary:
- Existing user changes to preserve:
- Changes made by this workflow:
- Latest commit:
- Processes/background tasks to inspect:

## Verification
| Criterion | Evidence/command | Status (`passed` / `failed/unmet` / `not run` / `waived`) | Result and evidence location | Remaining issue |
|---|---|---|---|

Record every required criterion with exactly one status from the listed set. `failed/unmet` and `not run` block acceptance unless a user-authored waiver names that criterion and states the decision to waive it; record the user's source and the waiver evidence. A baseline failure that remains unchanged is still `failed/unmet`, not a waiver. If a criterion or instruction requires CLI fixture/output inspection, record the command and fixture and save the inspected output at the evidence location. A prose summary without the required saved output does not satisfy that criterion.

Illustrative acceptance cases:
- A required check recorded as `not run` blocks acceptance. The fact that the same check was already failing on the baseline does not change that result.
- A user-authored decision naming “integration smoke check” and explicitly waiving it permits that criterion to be recorded as `waived`; an agent-authored rationale or a waiver that does not name the criterion does not.
- An `active` delegate blocks acceptance. If it fails and is replaced, record the failure's recovery/replacement outcome and add the replacement as a separate ledger row; reconcile both rows with the parent phase before acceptance.

## Risks / unresolved questions
-

## Handoff
- What is complete:
- What must not be repeated:
- Exact next action:
- Approval still required:
