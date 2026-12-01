---
name: mobile-design-guidance
description: Apply the project's mobile design preferences, Apple Human Interface Guidelines, native-first interaction patterns, cinematic visual direction, and motion principles when designing or implementing React Native and Expo interfaces.
---

# Mobile Design Guidance

Apply the project's established mobile design preferences when planning, designing, or implementing mobile interfaces.

This skill is model-invoked. Use it when the task materially involves a React Native or Expo application's UI, UX, navigation, components, visual design, motion, onboarding, or mobile-specific interaction behavior.

Do not use it for unrelated backend-only work, general programming questions, or web-only interfaces unless the user explicitly asks to apply the mobile design system.

## Source of truth

1. Find `DESIGN_PREFERENCES.md` in the current project root.
2. Read it before making design decisions.
3. Treat project-specific decisions and explicit user instructions in the current task as authoritative when they intentionally update or override the preferences.
4. If the file is missing, do not invent its contents. Ask whether the user wants to generate it with the `mobile-design-preferences` skill, or proceed using only the requirements explicitly supplied in the current task.
5. Do not read the skill's bundled source file as a substitute for the project's generated preferences document.

The preferences document is design guidance, not a mandate to install every listed dependency or use every visual effect in every screen.

## Operating workflow

### 1. Understand the requested work

Identify:
- The screen, component, flow, or interaction being changed.
- Whether the task is design, implementation, refactoring, or review.
- The target platform(s), especially whether iOS behavior is required.
- Existing project conventions and installed dependencies.
- Any explicit constraints such as performance, accessibility, offline behavior, or compatibility.

Ask a concise clarification only when a missing decision blocks a sound implementation. Otherwise, make conservative assumptions and state them.

### 2. Inspect the existing project

Before proposing code or changing files:
- Inspect the existing Expo SDK and React Native versions.
- Inspect routing, styling, component, theme, and animation conventions.
- Check whether relevant libraries are already installed.
- Reuse existing abstractions when they are sound.
- Avoid introducing a second design system or competing animation framework without a clear reason.

Do not assume a library is installed merely because it appears in `DESIGN_PREFERENCES.md`.

### 3. Translate preferences into concrete decisions

Apply the relevant parts of the preferences document:

- Visual direction, color tokens, typography, spacing, and radii.
- Native iOS navigation and interaction conventions.
- Component states and touch behavior.
- Motion tokens and animation principles.
- Cinematic artwork and asset strategy.
- Accessibility and reduced-motion requirements.
- Performance constraints and platform differences.

Use only the parts relevant to the requested feature. Do not add cinematic effects to ordinary screens simply because the overall product direction is cinematic.

### 4. Preserve native platform quality

For iOS:
- Respect safe areas, system status/navigation behavior, and platform conventions.
- Prefer native controls or platform-appropriate behavior when they improve usability.
- Make back navigation, sheets, alerts, menus, and keyboard behavior predictable.
- Support Dynamic Type, VoiceOver, sufficient contrast, and Reduce Motion.
- Do not claim that a custom component is HIG-compliant merely because it runs on iOS.

For cross-platform work:
- Identify intentional iOS/Android differences.
- Keep shared behavior consistent where appropriate.
- Use platform-specific implementations when the platforms genuinely require them.

### 5. Choose technologies by responsibility

Use the existing project stack first. When new technology is needed, select the smallest appropriate tool:

- React Native and Expo for the application.
- Expo Router for navigation when that is the project's routing choice.
- NativeWind or the project's established styling approach for layout and styling.
- Reanimated for UI motion and gesture-linked animation.
- Gesture Handler for complex touch interactions.
- Expo Haptics for meaningful tactile feedback.
- Rive for interactive, state-driven illustrations when its runtime is compatible.
- Skia for custom 2D drawing and visual effects.
- Expo Video for optimized pre-rendered cinematic sequences.
- Blender-produced assets for complex offline-rendered 3D scenes.
- Real-time 3D only when user interaction requires it and the native rendering path is verified.

Before adding or upgrading a dependency:
- Verify compatibility with the project's Expo SDK and React Native versions.
- Prefer official installation instructions.
- Account for native configuration and development-build requirements.
- Explain meaningful trade-offs.
- Do not install a library merely to reproduce a simple effect that can be implemented safely with existing tools.

### 6. Implement with consistency

- Use semantic design tokens rather than scattering raw values.
- Keep reusable components independent of feature-specific business logic.
- Centralize motion presets when the project has a motion system.
- Provide default, pressed, focused, selected, disabled, loading, and error states where relevant.
- Keep animation updates out of React render cycles when possible.
- Avoid unnecessary continuous animation, expensive blur, oversized textures, and unoptimized video.
- Provide static or reduced-motion alternatives for decorative animation.
- Keep essential information and actions accessible without animation.

### 7. Verify the result

Run the checks appropriate to the project and task:
- Type checking.
- Linting.
- Tests.
- Expo or native build checks where available.
- Platform-specific checks for native dependencies.
- Visual inspection on a simulator or physical device when available.

Do not claim visual correctness, smooth frame rates, HIG compliance, or device validation without evidence. If a simulator or physical device was unavailable, say what was verified and what remains unverified.

## Output expectations

For planning or design tasks, provide:
- The design decisions.
- Relevant components and interaction states.
- Motion behavior.
- Accessibility considerations.
- Asset requirements.
- Open questions or assumptions.

For implementation tasks:
- Follow existing project conventions.
- Summarize files changed and important decisions.
- Report checks actually run and their results.
- Identify remaining platform or device validation.

## Guardrails

- Do not copy proprietary screens, assets, branding, or animations from ElevenReader or another reference product. Use references for quality and broad design inspiration only.
- Do not invent product requirements, screen content, or backend behavior.
- Do not silently change the user's established design preferences.
- Do not force a dark theme, 3D, glass effects, gradients, or animation onto every screen.
- Do not sacrifice readability, accessibility, or responsiveness for visual effects.
- Do not claim that a design follows Apple's Human Interface Guidelines without evaluating the relevant guidance and actual implementation.
