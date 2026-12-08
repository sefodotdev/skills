# GitHub workflow

## Source of truth

Read `docs/agents/issue-tracker.md` first when present. It governs commands, issue hierarchy, dependencies, labels, and publishing. Otherwise GitHub is the user's default tracker. Use `gh` for native GitHub operations when required by the configured guide; use GitHub MCP only for a distinct useful capability. Never create/update the same object twice through different interfaces.

## L tasks

1. During planning, draft the spec and proposed ticket graph; do not publish implementation issues before user approval.
2. Show ticket titles, goals, boundaries, acceptance criteria, dependencies, and execution order.
3. Obtain explicit user approval of scope and decomposition.
4. Publish the spec and issues using the configured guide.
5. Verify every returned issue URL/ID and dependency. If one creation fails, record partial success and resume idempotently.
6. Update `.engineering/workflows/<slug>/workflow.md` with the confirmed issue IDs/URLs and approval evidence.

A single umbrella issue may be created during intake only if the tracker guide or user explicitly wants early tracking. It does not replace the spec or implementation ticket graph and does not authorize implementation.

## M tasks

Use one issue when useful/required by repo policy. Do not create artificial child issues.

## XS/S tasks

Follow repository policy. Do not manufacture an issue graph for ceremony.

## Wayfinder

Wayfinder's map/tickets and labels are governed by its original skill. Use only `wayfinder:*` labels for Wayfinder artifacts; do not apply normal triage labels.

## PRs

Link PR to issue using the configured convention. Verify the PR exists and contains the expected base/head. Apply the repo's configured label taxonomy (`size:`, `risk:`, `type:`, `change:` or equivalent) to both issues and PRs — an unlabeled PR is a traceability gap, not a cosmetic one. Do not merge or deploy without explicit approval. PR preparation is not merge authorization.

Distinguish delivery states in every status report: **implemented locally** (commits exist in a local branch), **verified** (checks/tests run and passed), **delivered** (commits pushed and PR head matches the verified commit). Work that is only implemented locally must be reported as such, with push awaiting approval if that is the blocker.

## Mutation safety

Before retrying a create/update after interruption or provider handoff, inspect tracker state to determine whether it already succeeded. Do not infer success from a shell command being started; require the returned URL/ID or a follow-up lookup.
