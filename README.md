# Skills

[![skills.sh](https://skills.sh/b/sefodotdev/skills)](https://skills.sh/sefodotdev/skills)

My agent skills for doing real engineering with coding agents — especially
inside [T3 Code](https://t3.codes), the open-source control plane that runs
Claude Code, Codex, Cursor, and friends in one interface.

This repo is a working collection, not a fresh take: it combines
[Matt Pocock's skills](https://github.com/mattpocock/skills) (the
grill → spec → tickets → implement pipeline), the
[pstack](https://github.com/backnotprop/pstack) skills (principles,
interrogation, and review loops), and a set of orchestration skills
written for multi-agent work in T3 Code.

The skills are small, composable, and meant to be hacked on. They work
with any model. Make them your own.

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
npx skills@latest use sefodotdev/skills --skill tdd
```

## Why these skills exist

Agents are fast, but fast and wrong is still wrong. Most of these skills
exist to fix the same handful of failure modes I kept hitting.

### #1: The agent didn't do what I wanted

You describe a change, the agent builds something plausible, and it's not
what you meant. The fix is a **grilling session** — making the agent
interview you until every branch of the design tree is resolved.

- `grilling` / `grill-with-docs` — relentless interview; the docs variant
  also sharpens your project's `GLOSSARY.md` and ADRs as it goes
- `to-spec` / `to-tickets` — turn the conversation into a spec and
  tracer-bullet tickets once you're aligned

### #2: The agent drowns in your project's language

Drop an agent into a repo and it guesses at jargon for a week. The fix is
a shared language: `domain-modeling` maintains a glossary and ADRs the
agent actually reads, and `writing-for-agents` keeps `AGENTS.md`/skill
docs tight enough to be used.

### #3: The code doesn't work

Alignment isn't enough — the agent still needs feedback loops. `tdd`
forces red-green-refactor at agreed seams, `diagnosing-bugs` wraps
debugging in a gated loop instead of guess-and-check, and
`principle-prove-it-works` bans declaring done on a proxy.

### #4: Everything becomes a ball of mud

Agents accelerate entropy as much as code. `codebase-design`,
`improve-codebase-architecture`, `architect`, and the
`principle-*` skills push back: deep modules, clean seams, illegal
states unrepresentable, and `blast-radius` / `interrogate` to prove a
change is safe before it ships.

### #5: One agent session isn't enough

Big work outlives a context window. `wayfinder` plans huge efforts as a
map of decision tickets; `implement-spec` fans implementer subagents
across the ready frontier; and the `engineering-orchestrator` /
`engineering-planner` / `engineering-executor` trio routes work through
T3 Code's delegation and worktree model so planning, execution, and
review stay separate.

## Reference

### Engineering workflow

The Matt Pocock pipeline: align → spec → tickets → implement → review.

- **grilling** — interview the user relentlessly until the design tree is resolved
- **grill-with-docs** — same, plus builds `GLOSSARY.md` and ADRs inline
- **domain-modeling** — sharpen the domain model: challenge terms, stress-test edge cases, update docs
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
- **retro** — suggest environment improvements after a session
- **teach** — teach the user a concept over multiple sessions in this workspace

### pstack methods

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
- **principle-boundary-discipline** — concentrate guards at system boundaries
- **principle-prove-it-works** — verify against the real artifact, not a proxy
- **principle-redesign-from-first-principles** — integrate new requirements structurally
- **principle-separate-before-serializing-shared-state** — eliminate sharing before serializing
- **principle-type-system-discipline** — make illegal states unrepresentable
- **setup-pstack** — configure which models pstack roles use and at what reasoning budget

### T3 Code orchestration

Skills that drive T3 Code's multi-agent model: threads, delegation,
worktrees, and cross-provider handoffs.

- **engineering-orchestrator** — sole entry point for engineering work: classify, route, coordinate GitHub + T3 delegation, enforce approvals
- **engineering-planner** — planning specialist: resolve requirements and uncertainty, produce approved specs and work items
- **engineering-executor** — delivery specialist: implement approved scope, verify, get independent review, prep the PR
- **ai-preference-memory** — capture corrections and rejected output into a global preferences file, propagate into `AGENTS.md`
- **context7-mcp** — up-to-date library/framework docs via Context7
- **find-skills** — discover and install skills from the ecosystem
- **publish-html-plan** — publish an HTML plan/report to a hosted archive *(personal workflow — needs its own setup)*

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
<skill-name>/
  SKILL.md            # required: frontmatter (name, description) + instructions
  agents/openai.yaml  # optional: per-tool invocation policy
  references/         # optional: docs loaded on demand
  scripts/            # optional: executable helpers
```
