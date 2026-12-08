---
name: setup-verification-skill
description: "Generate a project-local verification skill that launches and drives the real app the way a user does, then captures evidence. Use for /setup-verification-skill, \"give this repo a way to prove behavior\", or when a project has no scripted way to show that a change actually works."
disable-model-invocation: true
---

# Setup a verification skill

Tests check what someone thought to assert. A verification skill lets an agent run the app, use it as a user would, and show the result. Without one the agent's proof is "the tests pass", and you stay the QA.

This generates that skill for one project, tailored to the repo. Write it for an agent that reads it cold, mid-task, having never seen the app.

## 1. Interview the repo, not the user

Answer these from the codebase. Ask the user only what the code cannot tell you.

- **Surface.** What does a user actually touch: a web UI, a CLI or TUI, a desktop app, an API, a mobile app, a library? A repo can have several. Pick the primary one and name the rest.
- **Run.** How does the app start locally? Prefer the repo's documented dev command (package scripts, Makefile, README quickstart). Record ports, env vars, seed data, auth.
- **Drive.** How can an agent interact with it programmatically? Use existing harnesses first: Playwright or Cypress specs, expect scripts, PTY helpers, curl-able endpoints, a debug port. Only then pick a generic recipe: browser or CDP for web and Electron, tmux or a PTY for CLI and TUI, plain HTTP for services.
- **Observe.** What evidence can be captured? Screenshots, terminal transcripts, response bodies, logs, exit codes, database state.
- **Isolate.** Can two instances run side by side (ports, data dirs, profiles)? If not, say so in the generated skill. Refusing to double-drive a shared instance beats corrupting the user's session.

If the checkout does not build or start as it is, fix that first or report it precisely. A skill written against a broken base teaches wrong steps.

## 2. Choose where the skill lives

Write the generated skill into the project's own agent-skill directory. Detect it from what the repo already has, in this order: `.claude/skills/`, `.agents/skills/`, `.codex/skills/`, `.opencode/skill/`, `.cursor/skills/`. If none exists, use `.agents/skills/`. State the path you chose, because the next agent has to find it.

Name it `verify-<app>`, where `<app>` is the short name a user would say.

## 3. Generate the skill

Write `SKILL.md` with frontmatter (`name: verify-<app>`, and a description that names the app, the surface, and when to reach for it) and these sections, each grounded in what the interview found. No placeholders.

- **Launch.** The exact command that starts the app for verification, and how to tell it is ready (a log line, a prompt, a port that answers). Launch has to reach a usable state from an empty data dir, migrations and seed data included. Ready means usable, not merely that a process answers: a database health check can pass while its init scripts are still running. Include teardown. For a short-lived CLI or TUI there is no server to keep alive, so launch means build once, then start each drive in its own session.
- **Doctor.** One read-only check answering "is this instance worth driving": process up, right build, port owned by us, auth valid. The agent runs this first whenever anything looks off.
- **Drive.** The harness recipe with real selectors and commands from this repo. Prefer stable handles (ARIA labels, data attributes, prompt strings, route paths) over coordinates and tab order.
- **Evidence.** What to capture for a proof, and where it goes. Put it outside version control by default (a `.verify/` directory the repo gitignores) and name the path in the skill, so the executor can cite it in its return. Capture the action and the resulting state, not just the final screen. Verify side effects (files written, rows inserted, messages sent) alongside what is visible. Exercise the real user path, not internal setters or test-only endpoints. Mocks only where a production boundary already isolates the external system. When the safe path is a dry-run, observe what it actually skips instead of trusting its name, because some dry-runs still touch the network.
- **Cleanup.** How to tear down instances the run created. Never kill by process name. Kill what you started. Cleanup removes instances and scratch state, never the evidence.
- **Helpers.** Any script the skill ships is executable and its invocation is shown in the skill body. A helper the reader has to reverse-engineer is not a helper.

## 4. Seed the feature map

Create `features/README.md` next to the skill, plus one file per user-facing feature, starting with the top three to five you can identify from routes, commands, menus, or docs. Each file answers, in the user's terms:

- `Sub-features`
- `How to get to it (user POV)`
- `Driving it`, with the concrete commands or selectors
- `Gotchas`

If seed data lacks a precondition a journey needs, the journey reports a failure and the reason goes in that feature's `Gotchas`. Never weaken the journey to make it pass. The map is the project's maintained verification source, so a proof that drives one convenient entry point is incomplete when the map lists others.

## 5. Prove the generated skill before handing it over

Run its own instructions end to end once: launch, doctor, drive one mapped feature, capture evidence, clean up. After cleanup, confirm the evidence still exists at the path the skill names. A cleanup that eats the proof fails this step.

Fix what fails, and run cleanup after every failed iteration too, so broken attempts do not strand processes and ports. A generated skill that was never executed is a draft, not a deliverable.

If you proved it in a stand-in (a container instead of a fresh machine, a local stack instead of a remote one), list every setup step the stand-in did that the target will not. Those steps stay unverified until a run on the target covers them.

## 6. Hand over

Report the path, the surface you chose, the one feature you drove, where the evidence landed, and anything still unverified. Point at `maintain-verification-skill` for keeping the map honest as the app changes.
