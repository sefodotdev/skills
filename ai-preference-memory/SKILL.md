---
name: ai-preference-memory
description: Automatically capture negative feedback, corrections, rejected AI output, and post-output preference changes in one global personal-preferences Markdown file, then propagate the applicable lesson into the current workspace's AGENTS.md. Use whenever the user says an AI result is wrong, unwanted, annoying, or not to their taste; corrects or reverses AI-produced code, UI, writing, images, plans, or other work; or states how AI should behave next time. Do not trigger for an initial request, neutral status question, or a change unrelated to prior AI work.
---

# AI Preference Memory

Build a global record of what the user dislikes in AI work, then make the applicable instruction active in the current project. Capture the lesson without interrupting the user's main task.

## Shared journal

Use exactly one journal across projects and installed copies of this skill:

`~/.config/ai-preferences/preferences.md`

Keep the journal outside every skill and project directory. It is the only preference journal across all projects and installed copies of this skill. Installed copies must never replace, move, or delete it.

If it does not exist, create its parent directory and initialize it with:

```markdown
# Personal AI Preferences

This file records corrections and negative feedback about AI-produced work. Treat durable preferences as guidance, not as permission to override an explicit request.

## Durable preferences

<!-- Consolidated rules supported by explicit feedback or repeated incidents. -->

## Incident log

<!-- Append new incidents in reverse chronological order. -->
```

The Terra collector owns reads and writes to this file. The main thread must not edit it during a capture. The main thread owns the current workspace's `AGENTS.md`, which the collector must not edit. This split avoids both agents writing the same file.

## Trigger boundary

Capture when the current message or action clearly reacts to AI-produced work, including:

- The user says the result is wrong, ugly, generic, overcomplicated, incomplete, misleading, frustrating, or otherwise unwanted.
- The user asks to undo, redo, remove, replace, restyle, simplify, or correct something the AI just produced.
- The user directly edits or describes changing AI-produced code, UI, copy, media, a plan, or another artifact because they dislike the result.
- The user states a prospective rule such as “never do this,” “always do that,” or “next time…” in response to AI behavior.
- The user rejects the AI's process, communication style, assumptions, tool choice, or level of autonomy.

Do not capture:

- Requirements in the user's initial brief before any AI result exists.
- Neutral iteration that carries no corrective or preference signal.
- A defect discovered independently in human-authored or third-party work unless the user connects it to AI behavior.
- Facts that matter only to the current task and imply no lesson about future AI work.
- The same correction twice in one turn.

When uncertain, require evidence in the user's own words. Do not infer anger, taste, or a durable preference merely from a terse instruction.

## Delegate collection

For every qualifying user turn, start exactly one collector subagent using `gpt-6.1-terra` with reasoning effort `medium`. If the turn contains several distinct corrections, the same collector records each one; never start concurrent collectors that can write the journal from the same thread. Terra performs only preference-memory work: it analyzes the correction, updates the global journal, and returns the applicable project instructions. It must not modify the user's code, UI, deliverables, project configuration, or `AGENTS.md`.

Use the environment's child-agent mechanism, not a new top-level thread or workflow:

- In T3 Code, call `orchestrator_capabilities` once per thread before the first delegated capture, then use `delegate_task` with `mode: "wait"`, `isolation: "shared"`, `role: "general"`, target model `gpt-6.1-terra`, and target option `effort: "medium"`. Shared isolation is required so Terra can update the one global journal.
- In Codex multi-agent environments, use `spawn_agent` with `fork_turns: "none"`, model `gpt-6.1-terra`, and reasoning effort `medium`, then wait for its result.
- In another host, use its equivalent isolated child-agent facility only if it can select both the exact model and effort.

Provide Terra only the minimum useful evidence:

1. The relevant AI output or a concise factual description of it.
2. The user's correction or negative feedback verbatim.
3. The corrective change made or requested.
4. The global journal path and the journal entry schema below.
5. Enough current-project context to scope one reusable `AGENTS.md` instruction.

Tell Terra to read the current journal immediately before editing it, identify duplicates, contradictions, and recurring patterns, and use `apply_patch` or an equivalent context-checked atomic edit for the smallest safe change. It must never rewrite the full journal from a stale copy. If its patch conflicts because the file changed concurrently, it must reread, merge, and retry rather than overwrite newer content. It must distinguish explicit preference from inference, avoid diagnosing the user's emotions, remove secrets and unnecessary proprietary code, and preserve meaningful concrete detail.

After updating the journal, Terra must return exactly this handoff to the main thread:

```text
Incidents:
- AP-YYYYMMDD-HHMMSS: created | updated | deduplicated
Project instructions:
- <concise imperative instruction> | Scope: <where it applies> | Evidence: explicit | inferred | Source: AP-...
```

Terra returns `Project instructions: NONE` when the incidents have no useful project-level rule. It must not return broad advice unsupported by the user's correction.

If the exact Terra model or medium effort is unavailable, do not silently substitute another model. Continue the user's main task, do not update the global journal or project `AGENTS.md`, and mention briefly that this incident could not be captured because the required collector was unavailable.

## Terra writes one evidence-based incident

Terra uses a stable ID in the form `AP-YYYYMMDD-HHMMSS`. It adds the new incident immediately below `## Incident log` so the log remains reverse chronological:

```markdown
### AP-YYYYMMDD-HHMMSS — Short neutral title

- **Area:** Code | UI/UX | Writing | Image | Video | Research | Planning | Communication | Tool use | Other
- **What the AI did:** Concise factual description.
- **User signal:** Short verbatim quote or close paraphrase of the correction.
- **Preferred behavior:** A specific instruction future AI can follow.
- **Scope:** Where the preference applies; include important exceptions.
- **Evidence:** Explicit | Inferred from correction
- **Status:** Candidate | Durable
- **Occurrences:** 1
```

Terra uses `Durable` immediately only for an explicit prospective rule or an unmistakable statement of taste. Otherwise it uses `Candidate`.

Before adding a new incident, Terra compares it with the existing journal:

- If it describes the same event, do not add it again.
- If it repeats the same lesson in a later event, add the incident, increment the related rule's occurrence count, and consider promotion to `Durable`.
- If it contradicts an existing preference, retain both pieces of evidence, narrow their scopes when supported, and mark the conflict. Never silently overwrite the older rule.

Terra maintains `## Durable preferences` as a compact set of current rules. It adds or updates a rule when it is explicit or supported by at least two separate incidents. Each rule must cite its incident IDs:

```markdown
- **P-001 — Rule stated as an actionable preference.** Scope and exceptions. Evidence: AP-..., AP-....
```

Do not turn one correction into a universal rule. Prefer scoped guidance such as “For dense admin dashboards…” over “Never use cards.”

## Main thread updates the workspace AGENTS.md

After Terra returns, the main thread applies the handoff to `AGENTS.md` in the main workspace root for the current task. If several workspace roots exist, use the root containing the files being changed. Create `AGENTS.md` when it does not exist.

The main thread must:

- Read the entire existing `AGENTS.md` first and preserve all human-authored instructions.
- Add or maintain a `## Learned AI preferences` section.
- Add only Terra's returned project instruction, rewritten only as needed to be a clear imperative sentence.
- Include the global incident ID in an HTML comment so the visible instruction stays clean: `<!-- ai-preference: AP-... -->`.
- Deduplicate by incident ID and meaning. Update an existing learned rule instead of adding a near-duplicate.
- Keep project scope explicit. Do not copy the incident narrative, user quote, emotional language, or global journal into the repository.
- Treat existing human-authored project instructions as higher priority. If the returned instruction conflicts with them, do not insert it; retain the global incident and mention the conflict briefly.

Use this shape:

```markdown
## Learned AI preferences

- For this project's dense admin screens, keep data surfaces flat and reserve cards for grouped actions. <!-- ai-preference: AP-20261106-143000 -->
```

Only the main thread edits `AGENTS.md`. Terra must never edit it.

## Preserve the main task

Capturing memory is secondary to fixing or responding to the issue that triggered it. Start Terra early when possible, continue the requested work, wait for its handoff, and update the workspace `AGENTS.md` before the final response. Do not ask the user to approve each entry. Do not expose Terra's analysis. A brief final note such as “Captured this globally and updated this project's AI instructions” is enough.
