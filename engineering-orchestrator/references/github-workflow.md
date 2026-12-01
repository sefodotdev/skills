# GitHub workflow

## Source of truth and tool choice

Read `docs/agents/issue-tracker.md` when present. Matt's GitHub tracker template specifies `gh` CLI for tracker operations, including issue dependencies and Wayfinder operations.

Use this precedence:
1. Use GitHub MCP for reads/actions only when the relevant capability is available and reliable.
2. Use `gh` as the canonical path for operations required by Matt's tracker instructions, especially native blocking links, sub-issues, labels, issue closure, and PRs.
3. Never create/update the same object through MCP and CLI. Verify after every write.

Before the first issue creation in a session, verify the repository owner/name with `gh repo view --json nameWithOwner`. Never create issues in an upstream repository by accident.

## Ordinary implementation issues

Create one issue for each meaningful code change, including XS/S work, because this user wants traceability.

Issue body:

```markdown
## Goal
User-visible outcome.

## Context
Current behavior and relevant background.

## Proposed approach
Short plan, or link to a spec.

## Acceptance criteria
- [ ] Observable result 1
- [ ] Observable result 2

## Verification
Relevant tests/checks.

## Risks
Known impact and rollback considerations.
```

Use labels as applicable:

- Size: `size:xs`, `size:s`, `size:m`, `size:l`
- Risk: `risk:low`, `risk:medium`, `risk:high`, `risk:critical`
- Type: `type:feature`, `type:bug`, `type:refactor`, `type:chore`, `type:docs`, `type:security`
- Status: use the project's configured triage/status vocabulary. Do not invent a competing status taxonomy if Matt setup already configured labels.

Do not blindly apply every label. Every ordinary implementation issue should have one size, one risk, and one type. Status labels follow the configured tracker process.

For tickets produced by `to-tickets`, follow Matt's issue template and `ready-for-agent` convention. Do not send generated implementation tickets through `triage`; triage is for incoming raw requests/bug reports.

## Wayfinder exception

Wayfinder maps and decision tickets:
- Map: `wayfinder:map`
- Decision tickets: one of `wayfinder:research`, `wayfinder:prototype`, `wayfinder:grilling`, `wayfinder:task`
- These are the only labels on the map and its decision tickets.
- Use GitHub native sub-issues and native issue dependencies when available.
- Claim a ticket by assigning it to the driving developer before work.
- Record resolution as a comment, close the ticket, and append a concise context pointer to the map.

Do not apply `size:*`, `risk:*`, `type:*`, `status:*`, or `ready-for-agent` labels to Wayfinder issues.

## Branch and PR policy

Default:
- Never implement features directly on the default branch.
- Use a branch per coherent change or integration effort.
- Commit in focused, meaningful units.
- Open a PR for every code change, including small changes.
- One PR can close one issue or several tightly related issues.
- A PR should not combine unrelated work.
- Link issues with `Closes #123` where closing is intended.
- PR labels inherit size/risk/type and add impact labels where useful: `change:breaking`, `change:database`, `change:security`, `change:ui`.

PR body should follow Matt `pr`:
- goal and why
- concise summary
- smallest useful visual or before/after evidence
- verification evidence
- blast radius
- one-way/two-way door assessment
- linked issues
- risks and rollback notes when relevant

## Merge and deployment

- Draft PR creation is allowed without asking.
- Do not merge to protected/default branch without explicit user approval during the initial trust-building period.
- Do not deploy without explicit user approval.
- Never force-push shared branches without explicit approval.
- Verify PR checks and review findings before requesting merge approval.


## Unified tracker authority

`docs/agents/issue-tracker.md` created by Matt `setup-matt-pocock-skills` is the operational source of truth. Do not assume GitHub issue hierarchy/dependency support or label vocabulary until that file is read. This user prefers GitHub. Use `gh` for native GitHub operations required by the tracker guide; GitHub MCP is complementary for distinct capabilities, never a second create path. Verify mutations. Wayfinder map and decision tickets carry only `wayfinder:*` labels.
