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
| Role | Mechanism | Child/thread ID | Provider/model | Worktree/branch | Effective runtime mode | Authorization basis | Blocking prompt/action | Status | Artifact/result |
|---|---|---|---|---|---|---|---|---|---|

## Nested child outcomes and retro disposition
Record every child started under a graph executor separately, including exploration, implementer, merger, review, and other child roles; record successful, failed, re-briefed/re-dispatched, out-of-slice, and under-verified outcomes even if work was later integrated, replaced, or discarded. Copy each child's role, identity/thread reference, brief or ticket reference, outcome, and verification status/evidence from the executor's per-child report. Apply the trigger evaluation and retro disposition procedure in orchestrator §5 to each child, and record the evaluation, evidence, disposition, and retro result (when run) in the table below. Never collapse nested children into an aggregate executor status.

| Child role | Child identity/thread | Brief/ticket reference | Outcome | Verification status and evidence | No evidence / report contradicts diff: evaluation + evidence | Re-brief / re-dispatch: evaluation + evidence | Out-of-slice changes: evaluation + evidence | Disproportionate effort: evaluation + evidence | Disposition (`ran` / `not needed`) | Retro result link (required when `ran`) |
|---|---|---|---|---|---|---|---|---|---|---|

Use one row per child role and identity. The table records §5's procedure; do not use a blank or aggregate status as a terminal disposition.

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
