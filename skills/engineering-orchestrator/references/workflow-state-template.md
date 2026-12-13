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
