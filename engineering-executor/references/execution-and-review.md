# Execution and review reference

## One issue vs graph

### Matt `implement`
Use for one approved ticket. It owns the single-ticket procedure: fetch ticket, implement with TDD where appropriate, run focused/full checks, call `code-review`, commit. Executor still validates the resulting diff and reports evidence to orchestrator.

### Matt `implement-spec`
Use for an approved ticket graph. It owns the integration branch, fresh context per ticket, per-ticket worktrees, merge integration tip, merger integration, newly unblocked frontier, final Matt `code-review`, fix rounds and worktree cleanup. Do not add another swarm/graph coordinator. If the skill's assumptions conflict with live T3 worktree/delegation mechanics, stop and adapt only through explicit compatible steps; do not pretend unsupported mechanics succeeded.

## TDD

Matt TDD is canonical for planned feature work. Pstack TDD adds a restraint check: only force TDD when a cheap, reliable behavior-level test seam exists. For bug fixes, prefer a regression test that fails before and passes after. If test setup is disproportionate, use another meaningful verification and state the limitation. Avoid duplicate-name ambiguity by verifying which `tdd` skill Codex resolves; use explicit path when needed.

## Review and proof

- Matt `code-review`: default independent review against repository standards and spec.
- Pstack `interrogate`: challenge high-consequence design/implementation assumptions; not every small change.
- Pstack `show-me-your-work`: concrete evidence against actual code/runtime for risky claims; not a generic style review.
- Pstack `prove-it-works`: verify the real artifact, not a proxy such as compilation alone.

Classify findings as proven, likely, or speculative. Fix proven defects and material likely risks; explain rejected speculative findings. Re-run checks after fixes.

## Post-work learning

- Matt `retro`: meaningful build, failed workflow, or environment change.
- Pstack `reflect`: extract durable learnings and propose edits.
- Pstack `correct`: encode repeated mistakes structurally (tests/types/lint/architecture) rather than adding prose.

Do not run all three reflexively. Do not edit original Matt/Pstack skills during normal execution; propose changes to the user or custom integration layer instead.
