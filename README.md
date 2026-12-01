# Fleet

A collection of agent skills. Each top-level directory is one skill: a folder
containing a `SKILL.md` file (with `name` and `description` frontmatter)
plus any supporting files such as `references/`, `scripts/`, `agents/`, or
extra Markdown docs.

## Install

Clone the repo, then run the sync script to install every skill into your
local AI tool skill directories:

```bash
git clone <this-repo> fleet
cd fleet
python3 syncSkills.py
```

By default this syncs to the skill directories used by the locally installed
shared agents, Codex, Claude, Cursor, OpenCode, and Antigravity. Missing tool
directories are skipped; it only manages skill names that exist in this repo
and never deletes unrelated installed skills.

Preview what would change without writing anything:

```bash
python3 syncSkills.py --dry-run
```

Install into custom locations instead of (or in addition to checking) the
defaults:

```bash
python3 syncSkills.py --target ~/.agents/skills --target /path/to/other/skills
```

Re-running the script is safe: unchanged skills are reported as `unchanged`,
modified ones as `updated`, and new ones as `installed`.

## Test a skill before installing

1. **Dry run** — `python3 syncSkills.py --dry-run` verifies every skill
   directory is discovered and reports what would be installed.
2. **Install to a scratch target** —
   `python3 syncSkills.py --target /tmp/my-skills` then inspect or point a
   tool at that directory.
3. **Invoke it** — start a new agent session in a project and ask for the
   skill by name or by a trigger phrase from its `description` in
   `SKILL.md`.

## Layout

```
<skill-name>/
  SKILL.md            # required: frontmatter (name, description) + instructions
  agents/openai.yaml  # optional: per-tool invocation policy
  references/         # optional: docs loaded on demand
  scripts/            # optional: executable helpers
```

Skill directory names must be unique — the installer rejects duplicates.
