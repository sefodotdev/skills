# Execution and review reference

## One issue vs graph

- Matt `implement`: one approved ticket; one bounded change, TDD where appropriate, checks, `code-review`, commit.
- Matt `implement-spec`: approved ticket graph; owns integration branch, fresh context per ticket, worktrees, merge/frontier progression, final review and cleanup. Do not add a second swarm/graph coordinator.

## TDD

Matt TDD is canonical for planned features. Pstack TDD adds restraint: do not force brittle/expensive tests when no reliable behavior-level seam exists. Bugs should have a regression test when a cheap reliable reproduction exists. If setup cost is disproportionate, use another meaningful proof and explain why.

## Review and proof

- Matt `code-review`: default independent review against standards and spec.
- Pstack `interrogate`: high-consequence challenge, not routine review.
- Pstack `show-me-your-work` / `principle-prove-it-works`: concrete evidence against actual code/runtime, not compilation alone.
- Classify findings as proven, likely, speculative. Fix proven defects and material likely risks; explain rejected speculative findings. Rerun affected checks.

## UI/UX evidence

For broad UI work, include a route/viewport coverage matrix. Capture baseline before changes and after implementation where feasible. Include desktop, tablet and mobile; key authenticated and unauthenticated journeys; loading/empty/error states where relevant. Verify keyboard/focus, contrast, responsive overflow, reduced motion and actual interaction behavior. Store screenshots in a reviewable location and link them in the PR. Do not commit huge binary screenshot sets without considering repo conventions and size; use PR attachments/artifacts if supported.

## Post-work learning

Matt `retro` belongs to the orchestrator, not to you: it fires per child thread on the orchestrator's mechanical triggers. Return the evidence it needs; do not run it yourself. Pstack `reflect`/`correct` for durable/repeated lessons. Do not run these reflexively. Do not edit upstream specialist skills during normal execution.
