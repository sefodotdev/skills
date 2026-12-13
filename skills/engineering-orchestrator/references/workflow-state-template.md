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
| Criterion | Evidence/command | Result | Remaining issue |
|---|---|---|---|

## Risks / unresolved questions
-

## Handoff
- What is complete:
- What must not be repeated:
- Exact next action:
- Approval still required:
