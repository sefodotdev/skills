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

## Return evidence

For an approved ticket graph executed by `implement-spec`, list every nested child separately in the executor's completion report, including exploration, implementer, merger, review, and other child roles. For each child, include:

- child role;
- identity and thread reference;
- assigned brief or ticket reference;
- outcome, including success or failure and any re-brief/re-dispatch or out-of-slice change;
- verification status and the supporting evidence (or the missing/contradictory evidence);
- an explicit evaluation of each orchestrator §5 retro trigger, with evidence for `met`, `not met`, or `unknown`: no evidence or a report contradicting the diff; re-brief/re-dispatch; changes outside the assigned slice; and effort far beyond what the slice warranted. Cite the child's report and diff, dispatch/steering history, brief, and runtime/turn/token records as appropriate to each trigger.

Include every child, including successful children and children whose work was later integrated, replaced, or discarded. Do not infer that a trigger was absent from an aggregate outcome. The orchestrator owns the independent trigger evaluation and final disposition; its record for each child must say `ran` or `not needed`, and include a retro result reference when `ran`. `Unknown` evidence requires running retro; `not needed` is allowed only when all triggers are supported as `not met`. An integration branch summary does not replace these per-child records, and no child may be hidden by the aggregate executor summary.

This report gives the orchestrator the evidence needed to evaluate the retro triggers in its delegation procedure. The executor supplies the evidence; the orchestrator owns the trigger evaluation and retro disposition.

## UI/UX evidence

For broad UI work, include a route/viewport coverage matrix. Capture baseline before changes and after implementation where feasible. Include desktop, tablet and mobile; key authenticated and unauthenticated journeys; loading/empty/error states where relevant. Verify keyboard/focus, contrast, responsive overflow, reduced motion and actual interaction behavior. Store screenshots in a reviewable location and link them in the PR. Do not commit huge binary screenshot sets without considering repo conventions and size; use PR attachments/artifacts if supported.

## Post-work learning

Matt `retro` belongs to the orchestrator, not to you: it fires per child thread on the orchestrator's mechanical triggers. Return the evidence it needs; do not run it yourself. Pstack `reflect`/`correct` for durable/repeated lessons. Do not run these reflexively. Do not edit upstream specialist skills during normal execution.
