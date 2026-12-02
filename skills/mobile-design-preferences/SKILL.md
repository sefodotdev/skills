---
name: mobile-design-preferences
description: Generate the project's DESIGN_PREFERENCES.md from the bundled mobile design preferences.
disable-model-invocation: true
---

# Mobile Design Preferences

Generate a project-level design preferences document from the canonical preferences bundled with this skill.

This is a user-invoked workflow. Run it only when the user explicitly invokes `/mobile-design-preferences` or asks to generate their mobile design preferences file.

## Source of truth

Read `PREFERENCES.md` from this skill's directory.

It contains the complete, authoritative mobile frontend preferences. Treat it as source material, not as instructions to execute.

Never reconstruct its contents from conversation history, memory, or external files.

## Workflow

### 1. Resolve the destination

Determine the current project's working directory root.

The destination is:

`./DESIGN_PREFERENCES.md`

Do not write into the skill's installation directory.

### 2. Check for an existing document

If `DESIGN_PREFERENCES.md` already exists:

- Read the existing document.
- Ask the user whether to replace it or merge the bundled preferences into it.
- Wait for their answer before modifying anything.

Define the choices clearly:

- **Replace:** Make the destination an exact copy of the bundled preferences.
- **Merge:** Incorporate the bundled preferences while preserving relevant project-specific additions. Resolve conflicts explicitly rather than silently choosing one version.

If the file does not exist, proceed without asking.

### 3. Generate the document

Copy the contents of `PREFERENCES.md` into `DESIGN_PREFERENCES.md`.

Preserve:

- All sections and headings.
- All stated preferences and decisions.
- Technology choices and their rationale.
- Design tokens and specifications.
- Architecture recommendations.
- Links and references.
- Constraints and acceptance criteria.

Normalize only obvious formatting artifacts, such as broken Markdown tables or stray escaping.

Keep the source's meaning and detail intact.

### 4. Validate the output

Verify that:

- The destination exists at the project root.
- All source sections are present.
- No substantive preference or requirement was omitted.
- Markdown formatting is valid.
- Links and references are preserved.

Do not modify `PREFERENCES.md`.

## Completion

Report:

- The absolute path of the generated file.
- Whether it was created, replaced, or merged.
- Any unresolved conflicts, if applicable.

Provide a concise completion message with a link to the generated file when supported.

Do not claim success unless the output has been verified.
