# Unified policy and specialist contract

This file resolves workflow overlap. It is subordinate to user decisions and repository rules, but authoritative over the generic routing of individual Matt/Pstack specialist skills.

## Ownership

| Decision/work | Sole owner | Specialists may do |
|---|---|---|
| Lifecycle, size/risk/uncertainty, route, approval gates | Orchestrator | Supply findings only |
| Requirements, research, architecture, spec, issue graph | Planner | Run named bounded planning procedure |
| Implementation strategy for approved scope, verification, review, PR | Executor | Run named bounded execution procedure |
| Ticket graph execution | Matt `implement-spec` once selected | Its own implementer/merger/review lifecycle |
| Final acceptance and user-facing status | Orchestrator | Report evidence |

No subordinate skill may silently change the selected lifecycle or create a second plan/ticket graph.

## Specialist decision table

| Specialist | Trigger | Owner | Boundary |
|---|---|---|---|
| Matt `wayfinder` | Huge/foggy effort beyond one session | Planner | Decision map only; one non-research ticket per session; `wayfinder:*` labels only; hand off when route clear |
| Matt `grill-with-docs` | Existing-repo requirements interview needed | Planner | User answers product questions; don't grill clear work |
| Matt `to-spec` | Decisions settled and spec warranted | Planner | Synthesize, don't re-interview |
| Matt `to-tickets` | Multi-session/workstream work | Planner | Vertical slices; show dependencies/granularity for approval |
| Matt `implement` | One approved issue/ticket | Executor | One ticket, fresh context, TDD where appropriate, verify, code-review, commit |
| Matt `implement-spec` | Approved multi-ticket graph | Executor | Owns integration branch, per-ticket contexts/worktrees, merging/frontier and final review; no other swarm |
| Matt `code-review` | Every substantive implementation PR or risk-appropriate review | Executor | Independent review against standards and spec; not implementer self-review |
| Matt `pr` | PR preparation | Executor | Does not merge |
| Project `verify-*` skill | Any user-visible change | Executor | Runtime proof (screenshot, transcript, response body); supplements review, does not replace it |
| `setup-verification-skill` | Project has no scripted way to drive the app | Orchestrator, as its own setup step | One-time generator, not a per-task step |
| Pstack `how` / `why` | Existing behavior / rationale | Planner or executor | Treat rationale as inference unless documented |
| Pstack `architect` / `arena` | Boundary design / materially competing approaches | Planner | `arena` only when options differ meaningfully; adapt harness-specific model behavior to T3 |
| Pstack `blast-radius` | Impact unclear or high coupling | Planner/executor | Risk analysis, not substitute for tests |
| Pstack `interrogate` | High-consequence proposal or decision | Planner/executor | Challenge panel, not default review on trivial work |
| Matt `codebase-design` | Meaningful module/interface design or architecture friction | Planner | Deep-module guidance; avoid turning it into a mandatory redesign for every task |
| Higgsfield `higgsfield-generate` | Requested image, video, audio, or 3D asset generation | Planner selects; executor integrates | Generation specialist only; no authority over application architecture or lifecycle |
| Higgsfield `higgsfield-websites` | User explicitly chooses a Higgsfield-platform website/app/game | Planner selects; executor validates | Platform-specific build path; never silently replace an existing project's stack |
| Higgsfield `higgsfield-video-explainer` | Requested narrated video explainer | Planner selects; executor integrates if app-bound | Video production workflow only |
| Higgsfield `higgsfield-brandkit` | Requested brand identity/brand collateral | Planner selects; executor integrates if app-bound | Brand production only; preserve user-approved brand facts/assets |
| Higgsfield `higgsfield-product-photoshoot` | Requested product photography | Planner selects; executor integrates | Product image production only |
| Higgsfield `higgsfield-marketplace-cards` | Requested marketplace listing visuals | Planner selects; executor integrates | Marketplace visual production only |
| Higgsfield `higgsfield-youtube-thumbnail` | Requested YouTube thumbnail | Planner selects | Thumbnail production only |
| Higgsfield `higgsfield-soul-id` | Explicit character/identity workflow need | Planner selects | Use only for its defined identity workflow |
| Pstack `show-me-your-work` | Risky claim needs concrete proof | Executor | Evidence-based verification, not style review |
| Matt `teach` | User asks/accepts learning | Orchestrator routes | Single canonical teaching workflow; preserve Matt workspace |
| Matt `retro` | Meaningful build or workflow failure | Orchestrator | Improvement review, not automatic every task |
| Pstack `reflect` / `correct` | Repeated/durable process failure | Orchestrator | Suggest structural lesson; do not run reflexively |

## TDD and review

Matt TDD is canonical for planned feature work. Pstack TDD supplies restraint: a test is not mandatory when no reliable seam exists or the harness cost is disproportionate. Prefer behavior-level tests. For bug fixes, add a regression test when a cheap meaningful reproduction exists. Avoid ambiguous same-name `tdd` and `teach` skills; invoke canonical Matt skill by path/name only after verifying the active skill resolution.

## Verification evidence

Tests assert what someone thought to assert. For user-visible work, acceptance needs runtime evidence from the project's verification skill: the real app driven the way a user drives it, captured at a path the executor cites. A diff plus green tests is not acceptance for user-visible behavior. When a project has no verification skill, the gap is recorded and `setup-verification-skill` is recommended as its own setup step, never improvised mid-task.

Matt `code-review` is the default review method. Pstack `interrogate` is for high-stakes independent challenge, not a replacement. Pstack `show-me-your-work` asks for runtime/artifact evidence. All review findings must be classified as proven, likely, or speculative; fix valid defects and rerun checks.

## Tracker precedence

The repository's `docs/agents/issue-tracker.md` defines tracker operations and Wayfinder implementation. The user's preferred tracker is GitHub. Do not assume labels or hierarchy until this guide is read. Use `gh` where the guide requires native GitHub functionality. MCP may be used for a distinct capability. Never perform duplicate mutations through both. If setup is absent, use Matt `setup-matt-pocock-skills` explicitly; do not guess tracker syntax.

## Pstack harness adaptation

Pstack was written primarily for Cursor. In T3/Codex:
- Do not invoke `poteto-mode` as a second coordinator.
- Do not assume `poteto-agent`, Cursor `Task`, Cursor model slugs, Cursor effort syntax, or `~/.cursor` paths.
- Read `~/.agents/pstack-models.md` only if present and relevant; use a configured model only if T3 advertises it as available.
- Preserve `arena`'s comparative method only when its runner/model requirements can be met by current T3 capabilities. Otherwise run a smaller valid panel or conduct a sequential comparison and disclose the adaptation.
- Keep Pstack principle skills as design/verification guidance, not another lifecycle.


## Deep-module design and verification

For meaningful feature or architecture work, prefer cohesive deep modules: substantial implementation hidden behind small, stable, intention-revealing interfaces. Depth is not file size, and this is not a mandate for monoliths or broad refactors. Planner considers boundaries and interface contracts when they materially affect the design; executor preserves those boundaries and tests observable behavior through public interfaces where practical. Retain lower-level tests when they cover unique logic. When replacing shallow internals, replace tests coupled only to the old decomposition with tests of the new contract. Use integration/E2E tests for important cross-boundary journeys, not as a blanket per-module requirement. Follow repository lint/typecheck/test policy; do not invent universal strict-lint requirements.

## Higgsfield specialist boundary

Higgsfield skills are optional creative-production specialists, not workflow authorities. The orchestrator routes only when the requested output matches a skill's documented purpose. Planner defines an asset contract and chooses the relevant specialist. Executor integrates and verifies generated assets in the target app. Read the selected skill and its referenced files before invocation; obey its CLI/model contracts, approvals, account/credit rules, and output requirements. Check actual tool/model availability rather than assuming it. Do not let a Higgsfield skill choose or migrate the app's architecture. In particular, `higgsfield-websites` is for an explicitly chosen Higgsfield-platform build; it is not the default path for an existing Next.js or other application.
