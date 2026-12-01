---
name: mobile-design-review
description: Audit a React Native or Expo application's screens, components, interactions, motion, accessibility, and performance against its DESIGN_PREFERENCES.md and relevant Apple Human Interface Guidelines. Produce prioritized, evidence-based findings and actionable fixes.
---

# Mobile Design Review

Perform a structured quality review of a React Native or Expo mobile interface against the project's documented design preferences and relevant platform conventions.

This skill is model-invoked. Use it when the user asks to review, critique, audit, evaluate, polish, or assess a mobile application's UI, UX, visual quality, animation, onboarding, accessibility, or native iOS experience.

Do not use it for unrelated backend reviews or web-only interfaces unless the user explicitly requests a mobile-design review.

## Review inputs and source of truth

1. Find and read `DESIGN_PREFERENCES.md` in the current project root.
2. Inspect the relevant source code, component implementation, navigation, theme, and animation setup.
3. Use screenshots, recordings, simulator access, or physical-device evidence when available.
4. Consult the relevant Apple Human Interface Guidelines for claims about iOS conventions.
5. Treat explicit current-task instructions as intentional overrides of older project preferences.

If `DESIGN_PREFERENCES.md` is missing, state that the project-specific baseline is unavailable. Continue only against the user's explicit requirements and relevant platform guidance; do not fabricate preferences.

## Review workflow

### 1. Establish scope and evidence

Determine:
- Which screens, flows, components, or interactions are in scope.
- Whether the review targets iOS only or multiple platforms.
- Whether the user wants a visual critique, code audit, accessibility review, performance review, or comprehensive review.
- What evidence is available: source code, screenshots, video, simulator, device, tests.

Do not claim to have visually inspected a screen if only source code was available. Do not infer runtime behavior from component names alone.

### 2. Review visual-system consistency

Evaluate the relevant areas:

**Visual direction**
- Does the interface follow the documented visual personality?
- Is cinematic styling reserved for meaningful moments?
- Are surfaces, depth, gradients, lighting, and glow restrained and coherent?
- Does the UI avoid looking like a web layout merely placed inside a phone?

**Color**
- Are semantic color tokens used consistently?
- Are dark and light themes coherent where both are supported?
- Is text and control contrast sufficient?
- Is meaning communicated by more than color alone?

**Typography**
- Is hierarchy clear?
- Are font sizes, weights, line heights, and spacing consistent?
- Is body text comfortably readable?
- Are expressive display styles used selectively?
- Does the layout handle larger text sizes?

**Layout**
- Are spacing and radii consistent with the design tokens?
- Are alignment, hierarchy, and density appropriate?
- Are safe areas respected?
- Do content surfaces remain visually distinct from navigation and controls?

### 3. Review native iOS behavior

When iOS is in scope, evaluate relevant HIG concerns:

- Navigation hierarchy, back behavior, and navigation bars.
- Safe areas and system bars.
- Sheets, alerts, menus, and dismissal behavior.
- Lists, settings rows, and separators.
- Touch target size and control affordances.
- Keyboard and form behavior.
- System materials and Liquid Glass usage.
- Dynamic Type and text scaling.
- VoiceOver labels, hints, and focus order.
- Contrast and non-color status communication.
- Reduce Motion behavior.

Do not apply every HIG pattern mechanically. Judge whether each convention is relevant to the specific screen and task.

Distinguish:
- **Native compatibility:** the component runs on iOS.
- **Platform appropriateness:** the component behaves in a way users expect on iOS.
- **HIG alignment:** the implementation meets the relevant design and accessibility guidance.

Do not label an interface "HIG-compliant" based on appearance alone.

### 4. Review motion and interaction

Evaluate:
- Whether motion communicates feedback, state, hierarchy, or spatial continuity.
- Consistency of timing, easing, and spring behavior.
- Responsiveness of buttons, cards, gestures, and navigation.
- Whether animation blocks or delays user tasks.
- Whether haptics are meaningful rather than excessive.
- Whether continuous effects are justified.
- Whether Reduce Motion is respected.
- Whether essential content remains accessible without animation.

Check for likely implementation risks:
- Frame-by-frame React state updates.
- Unnecessary component re-renders.
- Competing gesture handlers.
- Excessive simultaneous animations.
- Large animated surfaces or costly effects.
- Uncleaned listeners, timers, or animation resources.

Only report runtime performance problems as confirmed when supported by profiling or reproducible device evidence. Otherwise label them as risks to validate.

### 5. Review cinematic assets and 3D

Evaluate:
- Whether the visual asset supports the product's message.
- Whether the composition, lighting, and material treatment are coherent.
- Whether cinematic scenes are concise and skippable.
- Whether video and image assets are appropriately optimized.
- Whether assets load progressively and provide fallbacks.
- Whether real-time 3D is justified by actual interaction needs.
- Whether memory, rendering, and playback performance have been validated.

Distinguish asset-quality findings from implementation and runtime findings.

### 6. Review accessibility and usability

Check:
- VoiceOver semantics and focus order.
- Dynamic Type and layout resilience.
- Contrast and legibility.
- Touch target size.
- Reduce Motion alternatives.
- Clear focus, pressed, selected, disabled, and error states.
- Whether users can skip or control onboarding animation.
- Whether essential actions are understandable without visual effects.

### 7. Prioritize findings

Classify each finding:

- **P0 — Critical:** blocks core use, creates a serious accessibility barrier, or causes a severe platform failure.
- **P1 — High:** major usability, native behavior, visual consistency, or reliability problem.
- **P2 — Medium:** noticeable inconsistency or quality issue with a practical workaround.
- **P3 — Polish:** minor visual or interaction refinement.

For every finding, include:
1. Priority.
2. Screen or component.
3. Specific observed issue.
4. Evidence and source location, screenshot region, or reproduction steps.
5. Why it matters.
6. Recommended fix.
7. Whether the finding is confirmed or needs runtime validation.

Avoid vague comments such as "make it more polished" or "the animation feels off." Describe the actual behavior and the change needed.

## Output format

Use this structure:

# Mobile Design Review

## Scope and evidence
- Screens/components reviewed.
- Platforms covered.
- Evidence inspected.
- Limitations.

## Overall assessment
A concise summary of the strongest aspects and the most important weaknesses. Do not give an unsupported numerical score.

## Findings

Group findings by priority, highest first.

For each finding:

### [P1] Short, specific title
- **Location:**
- **Evidence:**
- **Issue:**
- **Impact:**
- **Recommended fix:**
- **Validation needed:** Yes/No

## What is working well
List concrete strengths supported by evidence.

## Recommended fixes
Provide an ordered, practical remediation sequence. Separate required fixes from optional polish.

## Validation checklist
List the tests needed to verify the changes, including device or accessibility checks where relevant.

## Guardrails

- Be specific, constructive, and evidence-based.
- Do not invent screenshots, device results, runtime behavior, or source locations.
- Do not confuse personal taste with a HIG violation.
- Do not recommend adding a library unless it solves a demonstrated problem.
- Do not recommend animation or 3D merely for decoration.
- Do not suggest copying another product's proprietary UI or assets.
- Preserve the project's stated design direction unless the user explicitly asks to reconsider it.
- When evidence is incomplete, label findings as hypotheses or validation risks rather than confirmed defects.
