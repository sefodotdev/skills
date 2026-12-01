# Fleet

A collection of agent skills, installable with the
[`skills`](https://skills.sh) CLI (`npx skills`).

Each top-level directory is one skill: a folder containing a `SKILL.md`
file (with `name` and `description` frontmatter) plus any supporting files
such as `references/`, `scripts/`, `agents/`, or extra Markdown docs.

## Install

From this repository:

```bash
npx skills add <owner>/<repo>          # this repo, once published
npx skills add . -g                    # or from a local clone, globally
```

Useful flags:

- `-l` / `--list` — list the skills in the repo without installing
- `-s, --skill <names>` — install only specific skills (`'*'` for all)
- `-a, --agent <agents>` — pick target agents (`'*'` for all detected)
- `-g, --global` — install at user level instead of project level
- `--copy` — copy files instead of symlinking
- `-y` — skip confirmation prompts

Install everything for every detected agent non-interactively:

```bash
npx skills add <owner>/<repo> --all
```

The CLI writes a `skills-lock.json` in the consuming project so installs
are reproducible (`npx skills experimental_install` restores from it) and
updatable (`npx skills update`).

## Test a skill before installing

1. **List what the repo ships** — `npx skills add . -l` discovers every
   skill and prints its description.
2. **Try without installing** — `npx skills use . --skill <name>` generates
   a prompt for one skill without installing it.
3. **Install to a scratch project** — clone this repo into a temp
   directory, run `npx skills add . -g` there or with `--copy`, then start
   an agent session and invoke the skill by name or by a trigger phrase
   from its `description`.

## Layout

```
<skill-name>/
  SKILL.md            # required: frontmatter (name, description) + instructions
  agents/openai.yaml  # optional: per-tool invocation policy
  references/         # optional: docs loaded on demand
  scripts/            # optional: executable helpers
```

Skill directory names must be unique — installers reject duplicates.
