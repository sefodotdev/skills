# Skills

[![skills.sh](https://skills.sh/b/sefodotdev/skills)](https://skills.sh/sefodotdev/skills)

My agent skills for real engineering with coding agents — built to run
inside [T3 Code](https://t3.codes), the open-source control plane that
orchestrates Claude Code, Codex, Cursor, and other agents across threads,
delegation, and git worktrees.

Most of the skills here are ones you already know: the
[Matt Pocock](https://github.com/mattpocock/skills) engineering pipeline
and the [t3-pstack](https://github.com/chhoumann/t3-pstack) methods — the
T3 Code adaptation of pstack, not the original upstream. What this
repo adds is the missing layer — three skills that make those specialists
work *together* under one coordinator instead of competing for the wheel,
plus a verification pair that captures runtime proof.

### Credits

- **Matt Pocock** — [mattpocock/skills](https://github.com/mattpocock/skills): the grill → spec → tickets → implement pipeline (`grilling`, `to-spec`, `to-tickets`, `implement`, `implement-spec`, `tdd`, `code-review`, `wayfinder`, `domain-modeling`, and friends)
- **t3-pstack** — [chhoumann/t3-pstack](https://github.com/chhoumann/t3-pstack): the T3 Code adaptation of pstack (not the original upstream) — principles, interrogation, and review loops (`architect`, `arena`, `blast-radius`, `interrogate`, `principle-*`, `show-me-your-work`, and friends)

The `engineering-orchestrator` / `engineering-planner` / `engineering-executor`
trio and the supporting orchestration skills are original to this repo.

## The engineering trio

```
you ──► engineering-orchestrator ──► engineering-planner ──► engineering-executor
        owns the lifecycle               resolves uncertainty            ships verified work
```

Three skills, three roles, one contract. The orchestrator is the sole
entry point; the planner and executor are subordinate specialists that
can never re-route the task or start a second coordinator.

### `engineering-orchestrator` — the coordinator

You describe an outcome; it does the engineering classification. It
inspects the repo (git state, AGENTS.md, tracker setup, lifecycle),
assigns size/risk/uncertainty, picks exactly one lifecycle route, enforces
the approval gates (one-way doors, destructive ops, deploys, merges),
delegates through T3 Code, and personally verifies delivery before
accepting it — a worker's summary is never proof.

It also owns the **specialist routing matrix**: which Matt/Pstack skill
gets invoked at which phase, so e.g. `implement-spec` is never wrapped in
a second swarm, Wayfinder tickets only ever carry `wayfinder:*` labels,
and Higgsfield media skills stay bounded creative producers that don't
get to make architecture decisions.

### `engineering-planner` — the thinking phase

Called only when the orchestrator routes to planning. It resolves *only
material* uncertainty — using the lightest adequate procedure: Matt's
`grill-with-docs` for unsettled requirements, `wayfinder` for destinations
too big for one session, `prototype` for runnable design questions,
`research` for external facts; t3-pstack's `how`/`why`/`architect`/`arena`/
`blast-radius`/`interrogate` selectively for technical unknowns. Then it
produces artifacts only when they earn their cost: an issue comment for
XS/S work, `to-spec` → `to-tickets` for L work. It returns a
decision-complete handoff and never writes product code.

### `engineering-executor` — the delivery phase

Executes the approved contract only: validates scope against the issue,
works on a task branch or T3-bound worktree (never the default branch),
picks exactly one implementation owner — Matt's `implement` for one
ticket, `implement-spec` for an approved graph, `diagnosing-bugs` for
hard bugs, `tdd` for planned features — applies t3-pstack principles where
their trigger matches, runs independent review (`code-review` +
`interrogate`/`show-me-your-work`), and returns runtime evidence as well as
test results, diff, and PR link. No scope expansion, no self-certified "done".

### Why this shape

The individual skills are great procedures, but left loose they fight:
two coordinators, a planner that starts implementing, an executor that
re-litigates settled decisions, a swarm wrapped around `implement-spec`'s
own swarm. The trio fixes that with explicit authority boundaries —
orchestrator owns lifecycle and acceptance, planner owns uncertainty,
executor owns delivery — while T3 Code supplies the mechanics: child
threads, isolated worktrees, cross-provider delegation, and one-button
PRs.

## Installation

```bash
npx skills@latest add sefodotdev/skills            # pick skills and agents interactively
npx skills@latest add sefodotdev/skills --all      # everything, every detected agent
npx skills@latest add sefodotdev/skills -l         # just list what's inside
```

Works with Claude Code, Codex, Cursor, OpenCode, Devin, and any other
agent the `skills` CLI detects. Installs write a `skills-lock.json` in
your project so teammates get the same versions; update later with
`npx skills@latest update`.

To try a skill without installing it:

```bash
npx skills@latest use sefodotdev/skills --skill engineering-orchestrator
```

This repo is also a [Capy](https://capy.ai) plugin — `plugin.json` at the
root declares every folder in `skills/`. Install it from Settings → MCP &
plugins → From GitHub repository, or open:

```text
https://capy.ai/settings/mcp?github=https://github.com/sefodotdev/skills
```

Start any engineering task by invoking `engineering-orchestrator` — it
routes to the right specialists itself.

## Reference

### T3 Code orchestration (this repo's core)

- **engineering-orchestrator** — sole entry point: inspect, classify, route, approve-gate, delegate via T3, accept delivery
- **engineering-planner** — resolve material uncertainty, produce proposed specs and proposed issue graphs, no product code
- **engineering-executor** — implement approved scope, verify, independent review, PR-ready evidence
- **setup-verification-skill** — generate a project-local skill that drives the real app and captures runtime evidence
- **maintain-verification-skill** — keep a project's verification feature map aligned with source and live behavior
- **find-skills** — discover and install skills from the ecosystem
- **publish-html-plan** — publish an HTML plan/report to a hosted archive *(personal workflow — needs its own setup)*

### Engineering workflow (Matt Pocock)

The pipeline the trio routes into: align → spec → tickets → implement → review.

- **grilling** — interview the user relentlessly until the design tree is resolved
- **grill-with-docs** — same, plus builds `GLOSSARY.md` and ADRs inline
- **domain-modeling** — sharpen the domain model: challenge terms, stress-test edge cases, update docs
- **codebase-design** — deep-module vocabulary and interface shape for design work
- **to-spec** — synthesize the conversation into a spec on the issue tracker
- **to-tickets** — break a spec into tracer-bullet tickets with blocking edges
- **implement** — build from spec/tickets, driving `tdd`, closing with `code-review`
- **implement-spec** — implement a whole spec on one integration branch with parallel subagents
- **wayfinder** — plan work too big for one session as decision tickets on a tracker
- **triage** — move issues/PRs through a triage state machine and write agent-ready briefs
- **setup-matt-pocock-skills** — one-time per-repo config: issue tracker, triage labels, doc layout

### Discipline and review

- **tdd** — red-green-refactor loop, one vertical slice at a time
- **diagnosing-bugs** — gated diagnosis loop for hard bugs and perf regressions
- **code-review** — two-axis review (Standards + Spec) as parallel subagents
- **pr** — PR body shape: smallest visual summary, evidence, merge-danger call
- **research** — investigate against primary sources, capture findings as a cited doc
- **prototype** — throwaway prototype to answer a design question
- **handoff** — compact the conversation into a handoff doc for the next agent
- **improve-codebase-architecture** — periodic scan for deepening opportunities, reported as an HTML report
- **writing-for-agents** — how to write a skill, an `AGENTS.md`, or any doc an agent reads
- **retro** — suggest environment improvements after a session
- **teach** — teach the user a concept over multiple sessions in this workspace

### t3-pstack methods

- **architect** — sketch types, signatures, and module structure before code
- **arena** — spawn N parallel candidates, pick a base, graft the winners' parts in
- **blast-radius** — find what a change could break elsewhere; prove the safety fact by running code
- **correct** — find repeated agent mistakes and make each one impossible
- **how** — "how does X work" walkthroughs before changing something
- **interrogate** — adversarial multi-model review to find blind spots
- **why** — cited read on design rationale, regressions, postmortems
- **reflect** — mine the transcript for durable learnings, route them into skill edits
- **unslop** — cut AI tells from writing
- **show-me-your-work** — TSV decision trail for long-running or unattended work
- **principle-fix-root-causes** — fix the highest-level cause that solves the symptom class
- **principle-test-behavior-not-implementation** — assert observable behavior instead of internal structure
- **principle-boundary-discipline** — concentrate guards at system boundaries
- **principle-type-system-discipline** — make illegal states unrepresentable
- **principle-sequence-verifiable-units** — order work so each unit ends in a check
- **principle-guard-the-context-window** — keep long work bounded and preserve attention
- **principle-prove-it-works** — verify against the real artifact, not a proxy
- **principle-redesign-from-first-principles** — integrate new requirements structurally
- **principle-separate-before-serializing-shared-state** — eliminate sharing before serializing
- **principle-type-system-discipline** — make illegal states unrepresentable
- **setup-pstack** — configure which models pstack roles use and at what reasoning budget

### Design, mobile, and media

- **impeccable** — design/critique/polish any frontend interface end to end
- **web-design-guidelines** — audit UI code against Web Interface Guidelines
- **mobile-design-guidance** — Apple HIG and native-first patterns for React Native/Expo
- **mobile-design-preferences** — generate a project's `DESIGN_PREFERENCES.md`
- **mobile-design-review** — audit RN/Expo screens against those preferences
- **typescript-best-practices** — TS/TSX conventions
- **vercel-react-best-practices** — React/Next.js performance rules from Vercel Engineering
- **higgsfield-generate** — images, video, 3D, and audio via Higgsfield AI
- **higgsfield-brandkit** — full brand systems: palettes, logos, typography, mockups, decks
- **higgsfield-product-photoshoot** — brand-quality product photography
- **higgsfield-marketplace-cards** — marketplace listing image cards
- **higgsfield-soul-id** — train a personalized identity model for faithful generation
- **higgsfield-video-explainer** — narrated explainer videos from ordered blocks
- **higgsfield-websites** — full-stack sites/apps/games on Cloudflare via Higgsfield
- **higgsfield-youtube-thumbnail** — high-CTR YouTube thumbnails and vertical covers

## Layout

```
skills/<skill-name>/
  SKILL.md            # required: frontmatter (name, description) + instructions
  agents/openai.yaml  # optional: per-tool invocation policy
  references/         # optional: docs loaded on demand
  scripts/            # optional: executable helpers
```
