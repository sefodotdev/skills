---
name: maintain-verification-skill
description: "Keep a project's verify skill and feature map aligned with current source and real app behavior. Use for /maintain-verification-skill or when asked to audit verification coverage."
disable-model-invocation: true
---

# Maintain a verification skill

The feature map can drift as the app changes. Check every mapped feature against source and the running app. Edit only the verification skill, its feature map, and its own harness helpers; report product defects without changing product code.

## Choose an outcome

- **Clean:** all mapped features and discovered user-facing surfaces are covered and verified; no change is needed.
- **Changed:** one focused PR contains proven corrections to the map, harness, or skill.
- **Blocked:** state what prevented complete source or live coverage.

## 1. Locate the skill and inspect the map

Find the project-local `verify-*` skill with launch and drive instructions and a feature map. Use the project convention, normally `.agents/skills/verify-*`. If multiple candidates exist, identify which covers the requested app; if none exists, recommend `setup-verification-skill`.

Read the map index and all feature files. Compare them with the current app's user-facing surface: routes, commands, menus, navigation, API entry points, and project docs. Check recent commits as a supplement. For every feature you identify as missing, cite a concrete source path, add it to the map, and include it in the live pass before reporting clean.

## 2. Check source in bounded readers

For each feature, trace its implementation and return a concise recipe plus any likely map drift with source paths. Use separate read-only child readers concurrently only when the current runtime supports them; otherwise do this sequentially. Readers do not drive the app or edit files.

Reconcile overlapping recipes into a small number of practical app states. Spot-check suspected drift. Every feature file needs a source-grounded summary before live verification.

## 3. Drive every feature live

Live verification is required even when the source appears unchanged. Follow the skill's launch model: drive one long-lived instance serially for servers and UIs, or use a fresh isolated session per drive for short-lived CLIs. Health-check before the first drive and after a failed drive. If the app is wedged while its process looks healthy, reset or relaunch it.

For every mapped and newly discovered feature:

- Exercise at least one real user path.
- Capture action and resulting state at the evidence path named by the skill.
- Check side effects where relevant.
- Confirm evidence survives cleanup.
- Clean up failed-run residue without stopping a shared instance.

Record unreachable features only with the concrete prerequisite and the route attempted. If the map omitted that prerequisite, correct the map. Re-drive any feature affected by a harness fix.

## 4. Triage findings

- Incorrect descriptions or missing prerequisites are map drift; correct them.
- Working behavior the harness cannot drive is a harness gap; fix it within the skill's directory and document its use.
- Broken app behavior is a product defect; report it for the user and keep it out of this PR.

## 5. Ship or report

For **Changed**, create one focused PR with proven corrections and inspect every changed file. For **Clean** or **Blocked**, do not create a PR. Report features covered, source paths consulted, evidence paths, unreachable prerequisites, fixes, and the outcome. Keep run notes in ignored `.verify/`; do not commit them.
