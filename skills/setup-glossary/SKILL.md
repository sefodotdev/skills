---
name: setup-glossary
description: Bootstrap a project's domain glossary from its existing code and documentation.
disable-model-invocation: true
---

# Set Up a Project Glossary

Run this manually once after `setup-matt-pocock-skills` when an established repo has no useful glossary yet. Inspect the existing project, create a grounded initial glossary, and report related workflow files that are missing or created only when needed.

## Explore the project

Work from the project root. Read the configured domain layout in `docs/agents/domain.md` when present, then inspect the root and relevant source/docs for existing domain language. Include, as applicable:

- Existing `GLOSSARY.md`, `GLOSSARY-MAP.md`, legacy `CONTEXT.md` or `CONTEXT-MAP.md`
- `AGENTS.md` or `CLAUDE.md` pointers to the agent skills configuration
- Domain language in product docs, README files, API/schema definitions, database models, enums, validation, and tests
- Project structure and package boundaries that could indicate multiple bounded contexts
- Existing ADRs at `docs/adr/` and context-specific ADR folders

Follow `docs/agents/domain.md` if it defines a layout. If it is absent, infer the layout from the repository and report that the setup configuration is missing. Preserve any existing glossary and extend or reconcile it instead of replacing it. Treat legacy context files as evidence; do not rename or delete them as part of this task.

## Build a grounded glossary

Use `domain-modeling/GLOSSARY-FORMAT.md` as the format reference when available. Add project-specific domain concepts, not implementation names or general programming terms. Keep definitions concise, define relationships with the project's canonical terms, and include `_Avoid_` synonyms only when the repo or user gives evidence that those terms are confusing or overloaded.

Use code and documentation to find candidate terms, but do not treat a class, table, endpoint, or variable name alone as proof of its business meaning. Separate clear evidence from inference. Ask the user focused questions for ambiguities that materially affect a definition. Do not write unresolved guesses as facts; finish by reporting important concepts that need confirmation.

Choose the file layout from the configured domain structure and repository evidence:

- **Single context:** create or update root `GLOSSARY.md`.
- **Multiple contexts:** create or update root `GLOSSARY-MAP.md` and the relevant per-context `GLOSSARY.md` files. Include only contexts supported by repository boundaries, and describe their relationships only when evidence supports them.

Do not create an empty glossary, an empty map, or an empty ADR directory. If there is not enough reliable domain evidence for an entry, explain that and ask the user rather than inventing content.

## Check related workflow files

At the end, report the state of the files that help the configured skills work together. Distinguish required configuration from optional, lazy artifacts:

- `docs/agents/domain.md` should exist after setup and describe where glossaries and ADRs live.
- `AGENTS.md` or `CLAUDE.md` should point agents to the configured `docs/agents/` guidance when such a file exists.
- `docs/agents/issue-tracker.md` configures `to-tickets`, `to-spec`, and `triage`; it is required for those tracker workflows.
- `docs/agents/triage-labels.md` is needed when the `triage` skill is installed and configured.
- `.scratch/` is needed only when the configured issue tracker is local markdown; create feature folders when work is added, not during glossary setup.
- `GLOSSARY.md` or the multi-context map and glossaries provide domain vocabulary to `triage`, `to-tickets`, `to-spec`, `tdd`, `diagnosing-bugs`, and architecture/design skills.
- `docs/adr/` and context-specific ADR folders are optional until a meaningful decision needs recording. Create them when the first ADR is written.
- `.out-of-scope/` is optional triage history; triage can use it when present.

This skill's scope is the initial glossary and this file inventory. Do not create tracker configuration, labels, issue files, or ADRs here. Report missing configuration and explain which workflows it affects.

## Finish

Summarize the glossary layout and entries created or updated, any unresolved terms, and the related workflow-file inventory. State clearly whether the glossary was seeded from existing project evidence or whether more user input is needed.
