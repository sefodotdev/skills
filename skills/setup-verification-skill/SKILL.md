---
name: setup-verification-skill
description: "Create a project-local skill for launching the real app, driving user-visible features, and capturing runtime evidence. Use for /setup-verification-skill or when a project lacks a verification skill for its app."
disable-model-invocation: true
---

# Set up a verification skill

Tests check what someone thought to assert. A verification skill drives the app as a user would and captures what happened. Generate it for the current project, grounded in its code and run commands, so an agent can use it cold in a later task.

## 1. Inspect the project

Answer these from the repository. Ask the user only about facts the code and docs cannot reveal.

- **Surface:** Identify the primary user-facing surface: web UI, CLI/TUI, desktop, API, mobile app, or library. Name other important surfaces too.
- **Launch:** Find the documented local start command, dependencies, ports, required environment, seed data, and authentication.
- **Drive:** Find the existing way to interact with the running app: browser automation, PTY, HTTP, or another project harness. Prefer existing harnesses and stable selectors.
- **Observe:** Identify useful evidence: screenshots, transcripts, response bodies, logs, exit codes, or persisted state.
- **Isolation:** Determine whether verification can use separate ports, data directories, and profiles without touching a user's running instance.

If the project cannot build or start, report the concrete blocker. Do not describe an un-runnable procedure as verified.

## 2. Choose the project-local path

Use `.agents/skills/verify-<app>/` as the canonical project-local location. This repository uses `.agents/skills/` for generated project skills. If the project already has other supported agent skill directories, link or copy the same skill into each applicable directory so each agent can discover it. Avoid divergent copies and report every path used. If the project has an established convention that differs, follow it and record the chosen path.

Use a short app name that users recognize. Add `.verify/` to the project's `.gitignore` if it is not already ignored.

## 3. Write the verification skill

Create `SKILL.md` with `name: verify-<app>` and a description naming the app, surface, and trigger. Include project-specific instructions for:

- **Launch:** Exact command and a readiness condition proving the app is usable, including migrations or seed data. Include teardown. For short-lived commands, build once and run each drive in an isolated session.
- **Doctor:** One read-only health check for process, build, port ownership, and authentication. Run it before driving when state is uncertain.
- **Drive:** Concrete commands or selectors for the real user path. Prefer accessible names, stable attributes, route paths, and prompt strings over coordinates.
- **Evidence:** Capture both the action and resulting state. Check relevant side effects as well as visible output. Save routine evidence under `.verify/` and name the exact paths to use. Use real user paths; use mocks only at an existing production boundary.
- **Cleanup:** Stop only processes and instances created by this run. Remove scratch data without deleting evidence.
- **Helpers:** Any helper must be executable, and its invocation must appear in the skill.

When reviewers need evidence in a PR, publish only the relevant small captures as PR attachments or another repository-supported artifact. Keep full local runs in ignored `.verify/`; do not commit bulky or unrelated evidence sets.

## 4. Seed the feature map

Create `features/README.md` and one file for each of the first three to five user-facing features found in routes, commands, menus, or documentation. Each feature file describes:

- Sub-features.
- How to reach it from a user's point of view.
- Concrete steps to drive it.
- Preconditions and gotchas.

Do not omit a feature because its prerequisites are unavailable in the current environment. State the prerequisite and how to verify that the feature is unreachable. Keep the map broad enough that future changes can be matched to the relevant feature.

## 5. Exercise the generated skill

Run its instructions end to end for one mapped feature: launch, doctor, drive, capture evidence, and cleanup. Confirm evidence remains at its named path after cleanup. Clean up after failed attempts too. Fix setup or instruction defects and repeat the relevant steps.

If a stand-in environment required extra setup, list those steps and mark them unverified on the target environment.

## 6. Hand over

Report the generated skill path(s), primary surface, feature driven, evidence paths, and anything still unverified. Point to `maintain-verification-skill` for future coverage checks.
