# Mandatory large-task gates

This reference is normative. It overrides any softer wording elsewhere in the package.

## Entry criteria

Treat the task as L when it spans multiple product areas or user journeys, changes architecture or shared contracts, requires a migration, spans multiple independent workstreams, or likely requires multiple sessions. One user journey crossing UI, API, and data layers is M only when no other L criterion applies. Examples of L work include “refactor the entire app UI/UX”, “modernize all dashboards”, “rewrite auth”, or “migrate the database”. Do not classify solely by file count or estimated coding time.

## Gate 0 — Freeze and establish state

- Inspect branch, diff, untracked files, recent commits, issues/PRs, running processes and existing artifacts.
- Preserve all existing changes.
- Create `.engineering/workflows/<slug>/workflow.md` from `workflow-state-template.md` unless an equivalent durable state file already exists.
- Record classification, current phase, known changes, and next permitted action.
- **This file is the first write of the workflow.** It must exist before any product-code edit, branch creation, or tracker mutation. If the workspace cannot be written, stop and report — do not proceed into implementation with state kept only in conversation memory.

No product-code edits at this gate.

**Resume rule:** on any continuation, handoff, or "continue" message, check for this file first. If it is missing on an L task, you are in an unknown phase: perform read-only audit only, create the file recording what you find, and report the gap. Never infer permission to implement from the absence of state.

## Gate 1 — Read-only audit

Produce evidence, not just a list of files. Inspect current user journeys, components, data/API boundaries, accessibility, responsive behavior, test coverage, CI, dependencies, and known constraints as relevant.

For broad UI/UX work, audit every major route and shared shell, group findings by user journey, identify design-system inconsistencies, and distinguish confirmed defects from recommendations.

Parallel read-only audits may be delegated to separate child threads (for example: architecture/routes, UX/accessibility, test/verification). Avoid redundant auditors. Every child must return concrete paths/evidence and must not edit files.

## Gate 2 — Dedicated planner child

Create a distinct planner child context using the supported live T3 mechanism. Do not invoke the planner skill only in the parent context and call that delegation.

The planner child prompt must say:
- this is planning-only;
- do not edit product code, install packages, create branches, or create issues;
- inspect source and audit findings;
- resolve material unknowns without asking the user to repeat known facts;
- use `grill-with-docs` only for unresolved product requirements;
- ask the whole currently answerable user-decision frontier in one round, and pause for the user's answers before resolving dependent decisions or calling the plan decision-complete;
- use T3's live pending-user-question path when available; otherwise return the complete question round to the orchestrator, which must present it, pause, and relay the answers to this same planner child;
- produce a decision-complete spec and proposed ticket graph;
- return evidence, assumptions, alternatives, acceptance criteria, verification and risks.

If no supported child mechanism exists, stop at this gate. Report the missing capability and do not silently continue in the parent.

## Gate 3 — Specification

The spec must include:
1. Goal and measurable outcomes.
2. Existing behavior and constraints.
3. User journeys / affected areas.
4. Functional and non-functional requirements.
5. UX/design/architecture decisions and rationale.
6. Accessibility, responsive, performance, security/data considerations as relevant.
7. Non-goals and compatibility constraints.
8. Acceptance criteria written as observable behavior.
9. Verification strategy (automated + manual + visual where relevant).
10. Rollout, migration, rollback or sequencing where relevant.
11. Open decisions and explicit user choices.

A broad design task should define design tokens, component ownership, page/workflow coverage, responsive breakpoints, motion/reduced-motion rules, accessibility, visual review matrix and screenshot evidence.

## Gate 4 — Ticket graph proposal

For multi-workstream L tasks, produce vertical slices or coherent bounded workstreams. Each proposed ticket must include:
- outcome and user value;
- scope and explicit non-scope;
- affected areas / ownership boundaries;
- dependencies and blocking edges;
- acceptance criteria;
- verification commands and manual checks;
- risk and rollback/compatibility notes where relevant.

Avoid arbitrary ticket inflation. Do not split only by technical layer if that leaves every intermediate ticket unusable. For broad refactors where vertical slices cannot remain green, document a safe expand-contract or foundation-first sequence.

Show the complete proposed graph and dependencies to the user before publishing implementation issues.

## Gate 5 — Explicit approval

Ask the user to approve or revise:
- scope and non-goals;
- significant design/architecture decisions;
- spec;
- ticket boundaries and dependencies;
- execution strategy.

The original request, “continue”, or an earlier approval of a different plan does not count as approval of this plan. Do not implement until approval is explicit.

## Gate 6 — Publish and verify tracker artifacts

After approval:
- publish the spec to the agreed canonical location;
- create/update GitHub issues using the repo tracker guide;
- establish dependencies/sub-issues as supported by the configured tracker;
- verify every issue URL/ID, title, labels, and dependency;
- record them in workflow state.

If publishing partially fails, record exactly which artifacts exist and resume idempotently. Do not create duplicates.

## Gate 7 — Dispatch execution

Only now may executor start. Choose:
- one ticket → Matt `implement`;
- multi-ticket graph → Matt `implement-spec`, which owns graph orchestration.

For any independent work outside `implement-spec`, require distinct child threads and isolated worktrees for concurrent code writers. Assign explicit file/component ownership and integration contracts. Do not have two writers edit the same shared foundation concurrently.

## Gate 8 — Integrate, verify, accept

Require:
- integrated diff review against spec and tickets;
- focused tests plus full relevant checks;
- independent review;
- visual inspection/screenshots for UI work;
- issue and PR traceability;
- updated workflow state with completed/remaining criteria.

A passing build is not sufficient evidence for a UI refactor. Do not mark complete while visual checks or key user journeys remain unverified.
