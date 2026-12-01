# Mobile App Design Preferences

## Apple-native interaction × cinematic visual storytelling

**Document purpose:** The user's personal mobile app frontend design
preferences. Treat this as the default design direction for mobile app
work unless the user says otherwise.

**Status:** Proposed direction and recommended frontend stack\
**Target platform:** iOS first, with Android support\
**Framework:** React Native with Expo\
**Development environment:** Ubuntu Linux on an HP EliteBook 850 G5 (16
GB RAM)\
**Design reference:** ElevenReader's polished UI, onboarding, animation,
and 3D presentation --- inspiration only; do not copy its proprietary
assets or exact interface.

------------------------------------------------------------------------

# 1. Product and design intent

The desired product experience is a premium mobile application with the
visual sophistication and motion quality that the user admires in
ElevenReader.

The design direction combines:

-   Apple-native look and feel.
-   Cinematic 3D onboarding.
-   Smooth screen transitions and micro-interactions.
-   Premium typography and editorial layouts.
-   Beautiful gradients, lighting, depth, and layered surfaces.
-   Interactive animated illustrations.
-   Native-feeling controls, navigation, gestures, and feedback.

## 1.1 Design philosophy

**Apple-native interaction, cinematic visual storytelling, and
custom-crafted motion.**

The application should feel familiar and intuitive when users navigate
it, while feeling memorable when they encounter onboarding, artwork,
transitions, and interactive moments.

The interface should not look like a website squeezed into a phone
screen. It should respect iOS conventions and use native behavior where
appropriate.

## 1.2 Visual personality

  Attribute         Direction
  ----------------- -------------------------------------------------
  Personality       Sophisticated, immersive, calm
  Interface         Native iOS conventions
  Visual language   Cinematic and editorial
  Motion            Fluid, organic, intentional
  Lighting          Soft ambient light, restrained glow
  Depth             Layered surfaces and selected 3D objects
  Typography        Expressive headlines, highly readable body text
  Overall style     Apple-native with cinematic visuals

## 1.3 Visual restraint

-   Use a dark-first design direction, while supporting light mode from
    the beginning.
-   Do not make every screen black, glowing, glassy, or animated.
-   Reserve dramatic visuals for meaningful moments such as onboarding,
    feature introductions, and selected hero areas.
-   Keep everyday screens calm, legible, and content-focused.
-   Avoid decorative motion that does not communicate state, feedback,
    hierarchy, or context.
-   Do not apply Liquid Glass effects to every card. Use system
    materials selectively for functional controls and navigation; keep
    content surfaces distinct and readable.

------------------------------------------------------------------------

# 2. User preferences and decisions

This section consolidates the user's stated preferences and the
decisions established during the conversation.

## 2.1 Explicit preferences

-   Preferred application framework: **React Native / Expo**.
-   Goal: **Build production iOS applications**.
-   Laptop RAM: **16 GB**.
-   Current development environment: Ubuntu Linux on an HP EliteBook 850
    G5.
-   Existing web-development familiarity: Next.js, TypeScript, Tailwind
    CSS, and shadcn/ui.
-   Desired design inspiration: ElevenReader.
-   Desired visual elements:
    -   Cinematic 3D onboarding.
    -   Smooth transitions and micro-interactions.
    -   Premium typography and layouts.
    -   Beautiful gradients, lighting, and depth.
    -   Native iOS look and feel.
    -   Interactive animated illustrations.
-   Overall style selection: **Apple-native with cinematic visuals**.

## 2.2 Conversation decisions and clarifications

1.  The user asked whether an iPhone emulator could run on their
    relatively weak HP laptop.
2.  The recommended development approach was Expo on Ubuntu, with
    physical-device testing and cloud iOS builds rather than attempting
    to run macOS/Xcode locally.
3.  The user confirmed React Native / Expo, a production iOS goal, and
    16 GB RAM.
4.  The user asked whether Next.js, Tailwind CSS, and shadcn components
    could be used in Expo.
5.  The architecture was clarified:
    -   Expo Router is the native application routing solution, not
        Next.js itself.
    -   NativeWind or UniWind can provide Tailwind-like styling for
        React Native.
    -   Web shadcn/ui components cannot simply be used as native iOS
        components because they rely on web primitives and
        browser-oriented dependencies.
    -   Native-first components should be created or selected for the
        mobile application.
6.  The user asked whether those components follow Apple's Human
    Interface Guidelines.
7.  The distinction was made between native compatibility and HIG
    alignment:
    -   A component can run on iOS without automatically following
        Apple's visual or interaction conventions.
    -   HIG alignment requires deliberate decisions about navigation,
        typography, controls, accessibility, motion, materials, and
        platform behavior.
8.  The user described ElevenReader as the visual reference, especially
    its UI, animations, onboarding animation, and 3D.
9.  The recommended direction became a custom native-first design system
    using Reanimated, Rive, Skia, and Blender, with selective real-time
    3D only when needed.
10. The user selected **Apple-native with cinematic visuals**, with all
    six desired visual characteristics listed above.

## 2.3 Important boundaries

-   This document specifies the **frontend only**.
-   Do not invent or prescribe a backend architecture, database,
    authentication provider, API design, or business domain.
-   Backend integration can be specified later when the product
    requirements are known.
-   Do not add a learning plan or study roadmap.
-   Treat the ElevenReader reference as inspiration for quality and
    visual direction, not as a request to clone its exact design or
    assets.

------------------------------------------------------------------------

# 3. Final recommended frontend stack

The following is the recommended stack for the stated goals. Prefer the
smallest set of technologies that meets the design requirements; avoid
adding libraries without a concrete use case.

## 3.1 Core application

  -----------------------------------------------------------------------
  Concern                 Recommended technology  Purpose
  ----------------------- ----------------------- -----------------------
  Mobile framework        React Native            Native iOS and Android
                                                  application UI

  App framework and       Expo                    Development, native
  tooling                                         modules, builds, and
                                                  project tooling

  Navigation and routing  Expo Router             File-based routing and
                                                  navigation

  Language                TypeScript              Typed application code

  Package manager         pnpm                    Dependency and
                                                  workspace management

  Development builds      Expo Development Builds Native development
                                                  runtime for libraries
                                                  not supported by Expo
                                                  Go

  iOS compilation and     EAS Build               Cloud-based iOS builds
  signing                                         from the Ubuntu
                                                  development machine

  iOS distribution        EAS Submit + App Store  Submission and beta
                          Connect / TestFlight    distribution
  -----------------------------------------------------------------------

**Important:** Expo is not Next.js for native mobile. Expo Router
handles app navigation. Next.js may remain a separate web application if
a web product is required.

## 3.2 Styling and design system

  -----------------------------------------------------------------------
  Concern                 Recommended technology  Purpose
  ----------------------- ----------------------- -----------------------
  Styling                 NativeWind, or React    Tailwind-like workflow
                          Native StyleSheet       or native styles

  Native system controls  `@expo/ui`, selectively Access to
                                                  SwiftUI-backed iOS and
                                                  Compose-backed Android
                                                  controls where
                                                  appropriate

  Design tokens           Typed TypeScript token  Central source of truth
                          files                   for colors, typography,
                                                  spacing, radii, and
                                                  motion

  Component library       Custom native-first     Consistent, HIG-aware
                          components              application components

  Icons                   `lucide-react-native`   Consistent vector
                                                  iconography
  -----------------------------------------------------------------------

### Styling decision

Use **NativeWind** if the priority is preserving the familiar Tailwind
authoring experience. Use `StyleSheet` or a hybrid approach when it
provides clearer control or better compatibility for complex native
components.

Do not assume that all CSS or browser behavior is available in React
Native. React Native layout and styling are not identical to browser
CSS.

### Component-library decision

The primary recommendation is a **custom native-first component
system**, rather than making Tamagui, gluestack-ui, React Native Paper,
or web shadcn/ui the mandatory foundation.

Rationale:

-   Web shadcn/ui is built for web technologies and cannot be directly
    treated as a native component library.
-   Tamagui and gluestack-ui can be useful, but their defaults do not
    automatically guarantee Apple HIG alignment.
-   React Native Paper is primarily Material Design-oriented.
-   A custom system gives precise control over native behavior, visual
    language, motion, and accessibility.

Libraries may still be adopted for individual components where they meet
the requirements and do not impose unwanted visual conventions.

## 3.3 Motion, gestures, and haptics

  -----------------------------------------------------------------------
  Concern                 Recommended technology  Purpose
  ----------------------- ----------------------- -----------------------
  Main animation engine   React Native Reanimated UI-thread animations,
                                                  transitions, shared
                                                  values, springs, and
                                                  worklets

  Gestures                React Native Gesture    Touch, pan, swipe, and
                          Handler                 gesture-driven
                                                  interactions

  Haptics                 Expo Haptics            Tactile feedback for
                                                  meaningful interactions

  Shared-element / layout Reanimated              Continuity between
  motion                  capabilities, where     related UI elements
                          supported               
  -----------------------------------------------------------------------

Reanimated should be the central engine for ordinary interface motion.
Avoid putting frequent animation updates through React state and causing
unnecessary component renders.

## 3.4 Interactive illustration and graphics

  -----------------------------------------------------------------------
  Concern                 Recommended technology  Purpose
  ----------------------- ----------------------- -----------------------
  Interactive vector      Rive                    State-driven
  animation                                       illustrations,
                                                  onboarding scenes, and
                                                  interactive artwork

  Custom 2D graphics      React Native Skia       Gradients, particles,
                                                  custom drawing, masks,
                                                  and visual effects

  Lightweight motion      Lottie, selectively     Pre-authored vector
  graphics                                        animations where
                                                  appropriate

  Video playback          Expo Video              Pre-rendered cinematic
                                                  scenes and animation
                                                  sequences
  -----------------------------------------------------------------------

Rive is especially suitable when an illustration needs to react to user
input or application state. Confirm the current React Native runtime,
Expo compatibility, and native build requirements before choosing a Rive
integration for production.

Skia is for custom graphics and rendering, not a replacement for the
entire native UI system.

## 3.5 3D and cinematic production

  -----------------------------------------------------------------------
  Concern                 Recommended technology  Purpose
  ----------------------- ----------------------- -----------------------
  3D authoring and        Blender                 Modeling, materials,
  rendering                                       lighting, camera
                                                  choreography, and
                                                  offline rendering

  Cinematic delivery      Optimized video         Efficient playback of
                          assets + Expo Video     rendered scenes

  Real-time 3D, only when Three.js / React Three  Interactive 3D objects
  justified               Fiber with a compatible 
                          native integration      

  Native graphics         Evaluate Expo GL /      Runtime integration for
  integration             supported native        real-time graphics
                          rendering solutions as  
                          needed                  
  -----------------------------------------------------------------------

### 3D strategy

Use a hybrid pipeline:

1.  Create complex hero objects and scenes in Blender.
2.  Build materials and lighting with controlled reflections, shadows,
    and highlights.
3.  Animate object and camera movement in Blender.
4.  Render cinematic sequences offline.
5.  Compress and optimize the rendered assets for mobile playback.
6.  Integrate them using Expo Video.
7.  Use real-time 3D only for experiences where users genuinely need to
    manipulate an object.

This approach avoids requiring the phone to render every complex
cinematic scene in real time and is more practical for the development
hardware.

------------------------------------------------------------------------

# 4. Design tokens

All design values should be centralized. Components should consume
semantic tokens rather than hardcoded colors, spacing values, or
animation durations.

The following values are initial design proposals and should be
validated through visual prototypes and accessibility testing.

## 4.1 Dark color palette

  Token               Hex         Intended use
  ------------------- ----------- -------------------------------
  `background`        `#101010`   Main application background
  `surface`           `#191919`   Standard content surfaces
  `surfaceElevated`   `#292929`   Elevated cards and panels
  `textPrimary`       `#F4F0E9`   Main text
  `textSecondary`     `#A5A19B`   Secondary text
  `accent`            `#C89B68`   Primary accent
  `accentGlow`        `#D7B68D`   Restrained ambient highlights
  `success`           `#8B9D87`   Success state

## 4.2 Light color palette

  Token               Hex         Intended use
  ------------------- ----------- -----------------------------
  `background`        `#F7F5F1`   Main application background
  `surface`           `#FFFFFF`   Standard content surfaces
  `surfaceElevated`   `#EAE6DF`   Elevated surfaces
  `textPrimary`       `#171717`   Main text
  `textSecondary`     `#77736D`   Secondary text
  `accent`            `#A87949`   Primary accent
  `accentGlow`        `#D4B38D`   Ambient highlights
  `success`           `#647D62`   Success state

## 4.3 Color-system requirements

-   Implement semantic tokens for backgrounds, surfaces, text, borders,
    accents, status colors, and overlays.
-   Support dark and light themes.
-   Do not rely on color alone to communicate status.
-   Check contrast for text and interactive controls.
-   Use gradients as decorative or illustrative treatments, not as a
    substitute for readable surfaces.
-   Ensure cinematic glow does not reduce text legibility.

## 4.4 Typography

Recommended typography roles:

-   **System font / SF Pro where available:** interface text,
    navigation, buttons, labels, and system-like controls.
-   **Editorial serif:** selected large headlines and storytelling
    moments.
-   **Monospaced type:** timestamps, playback metadata, and technical
    information where useful.

Initial type scale:

  Token                Size Usage
  ------------- ----------- ---------------------
  `display`       40--48 pt Cinematic headlines
  `h1`                32 pt Screen titles
  `h2`                24 pt Section headings
  `h3`                20 pt Card headings
  `body`              17 pt Main content
  `secondary`         15 pt Supporting text
  `caption`           13 pt Metadata

Typography requirements:

-   Support Dynamic Type and scalable text.
-   Preserve readable line lengths and line spacing.
-   Avoid excessively thin weights for small text.
-   Use expressive display typography sparingly.
-   Ensure text remains legible over artwork and video.
-   Do not assume an iOS system font file can be bundled or
    redistributed; use platform system fonts where appropriate and
    verify font licensing for custom fonts.

## 4.5 Spacing scale

  Token        Value
  ---------- -------
  `space1`      4 pt
  `space2`      8 pt
  `space3`     12 pt
  `space4`     16 pt
  `space5`     24 pt
  `space6`     32 pt
  `space7`     48 pt

## 4.6 Corner radii

  Token                    Value
  ---------------------- -------
  `radiusSmallControl`     12 pt
  `radiusButton`           16 pt
  `radiusCard`             20 pt
  `radiusSheet`            28 pt

Use consistent radii, but allow native system components to retain
platform-appropriate geometry.

------------------------------------------------------------------------

# 5. Apple Human Interface Guidelines requirements

**Native compatibility is not the same as HIG compliance.**

A component may run on iOS while still looking or behaving unlike a
well-designed iOS component. HIG alignment must be an explicit design
and implementation requirement.

## 5.1 Navigation

-   Use clear navigation hierarchy and predictable back behavior.
-   Use native-feeling navigation bars and titles.
-   Apply large titles where appropriate, not universally.
-   Respect safe areas and device-specific insets.
-   Avoid web-style navigation patterns that feel unnatural on iOS.
-   Use tab navigation only for the application's major top-level
    destinations.

## 5.2 Sheets, dialogs, and menus

-   Prefer native presentation behavior for sheets and alerts where
    appropriate.
-   Use appropriate sheet detents and dismissal behavior.
-   Provide a clear drag indicator when using a sheet presentation that
    supports it.
-   Do not use custom overlays when a native control provides the better
    experience.
-   Ensure dialogs are accessible and do not trap users unexpectedly.

## 5.3 Lists and settings

-   Use clear grouping and hierarchy.
-   Use separators and insets intentionally.
-   Keep row heights and touch targets comfortable.
-   Use native switches and pickers when appropriate.
-   Avoid making every list item a floating card.

## 5.4 Controls and touch targets

-   Use recognizable controls with appropriate feedback.
-   Make interactive targets comfortably tappable.
-   Provide pressed, selected, disabled, loading, and error states.
-   Provide haptic feedback only when it reinforces a meaningful
    interaction.
-   Do not replace familiar system controls with decorative custom
    versions without a reason.

## 5.5 Accessibility

-   Support Dynamic Type.
-   Support VoiceOver labels, hints, and logical focus order.
-   Maintain sufficient color contrast.
-   Avoid communicating meaning by color alone.
-   Support Reduce Motion.
-   Ensure controls remain usable with larger text and accessibility
    settings.
-   Provide accessible alternatives for visual-only animation and 3D
    scenes.

## 5.6 Materials and Liquid Glass

-   Use system materials selectively for functional controls and
    navigation.
-   Do not apply Liquid Glass styling to every content card or surface.
-   Keep content surfaces distinct from navigation and control layers.
-   Preserve readability and contrast over translucent materials.
-   Prefer native system implementations when available and appropriate.

------------------------------------------------------------------------

# 6. Motion design system

## 6.1 Motion principles

Every animation should have a purpose:

-   Communicate feedback.
-   Explain state changes.
-   Establish spatial continuity.
-   Guide attention.
-   Make an interaction feel responsive.
-   Support the product's visual storytelling.

Avoid motion that delays tasks, distracts from reading, or runs
continuously without purpose.

## 6.2 Motion tokens

Initial timing values:

  Token            Duration Usage
  -------------- ---------- --------------------------------------
  `instant`          100 ms Very fast feedback
  `fast`             160 ms Button and small control response
  `normal`           260 ms Card selection and local transitions
  `transition`       380 ms Screen and modal transitions
  `cinematic`        900 ms Deliberate visual reveal

Suggested spring configurations:

``` ts
export const motion = {
  duration: {
    instant: 100,
    fast: 160,
    normal: 260,
    transition: 380,
    cinematic: 900,
  },

  spring: {
    responsive: {
      damping: 20,
      stiffness: 220,
    },
    gentle: {
      damping: 24,
      stiffness: 120,
    },
    expressive: {
      damping: 16,
      stiffness: 90,
    },
  },
};
```

These are initial presets, not mandatory values. Tune them against real
devices and the intended interaction.

## 6.3 Motion technology responsibilities

### Reanimated

Use for:

-   Button and card interactions.
-   Screen transitions.
-   Animated layout changes.
-   Parallax movement.
-   Staggered reveals.
-   Gesture-driven animation.
-   Spring and timing-based motion.

### Gesture Handler

Use for:

-   Swipes.
-   Pans.
-   Drag interactions.
-   Gesture-controlled artwork.
-   Gesture-driven sheets and cards.

### Rive

Use for:

-   Interactive onboarding illustrations.
-   State-driven animated objects.
-   Animated brand marks.
-   Illustrations that react to user choices.
-   Complex vector animation that would be cumbersome to coordinate
    manually in React.

### Skia

Use for:

-   Animated gradients.
-   Particle effects.
-   Custom masks and drawing.
-   Audio visualizations.
-   Glow and fluid-like effects.
-   Custom visual layers.

### Expo Haptics

Use for:

-   Meaningful selection.
-   Confirmations.
-   Important state changes.
-   Tactile button feedback where appropriate.

Avoid excessive haptics.

## 6.4 Signature interaction specifications

### Tactile buttons

-   Scale slightly on press, for example from `1` to approximately
    `0.97`.
-   Return with a responsive spring.
-   Optionally trigger a subtle haptic.
-   Include pressed, disabled, loading, and accessibility states.

### Interactive cards

-   Animate selection with a spring.
-   Use restrained scale, elevation, border, or color changes.
-   Make selected state obvious without relying only on color.
-   Support reduced-motion alternatives.

### Parallax hero

-   Use small, controlled movement based on touch or device motion where
    appropriate.
-   Separate foreground and background layers.
-   Avoid excessive movement that causes discomfort.
-   Provide a static or reduced-motion alternative.

### Typography reveal

-   Fade and translate text into place.
-   Use short stagger intervals for lines or words.
-   Never force users to wait through long text animations.
-   Respect reading speed and accessibility.

### Navigation transitions

-   Maintain spatial continuity between related screens.
-   Use consistent transition timing.
-   Avoid gratuitous transitions between unrelated content.
-   Preserve native back-navigation expectations.

## 6.5 Performance architecture

-   Keep high-frequency animation work off the React render cycle.
-   Use Reanimated shared values and worklets appropriately.
-   Avoid using React state for frame-by-frame animation.
-   Keep animated layers limited and intentional.
-   Profile on physical devices.
-   Avoid continuously animating large, expensive surfaces.
-   Respect reduced-motion preferences.

------------------------------------------------------------------------

# 7. Cinematic 3D and visual asset pipeline

## 7.1 Recommended hybrid approach

Use offline-rendered 3D for cinematic scenes and real-time graphics only
where interaction requires it.

### Offline cinematic pipeline

1.  Model the object or scene in Blender.
2.  Create materials, reflections, shadows, and lighting.
3.  Animate object movement and camera choreography.
4.  Render a short sequence.
5.  Optimize video dimensions, bitrate, and codec for mobile.
6.  Integrate using Expo Video.
7.  Preload where appropriate and provide a fallback image.

### Real-time 3D pipeline

Use real-time 3D only when users need to manipulate or explore an
object.

Potential technology: Three.js / React Three Fiber with a compatible
React Native integration. Validate current compatibility and native
rendering requirements before implementation.

## 7.2 Asset selection guide

  Visual requirement                        Preferred technology
  ----------------------------------------- -------------------------------------------
  Rotating glass sphere in onboarding       Blender-rendered video
  Interactive animated illustration         Rive
  Fluid gradient background                 Skia
  Interactive 3D object                     Real-time 3D after feasibility validation
  Floating particles                        Skia
  Animated audio waveform                   Skia
  Cinematic onboarding transition           Blender video + Reanimated
  Lightweight decorative vector animation   Lottie, selectively

## 7.3 Mobile asset constraints

-   Keep video sequences short and optimized.
-   Avoid unnecessarily high resolution.
-   Compress assets without visible quality loss.
-   Avoid loading all cinematic assets at startup.
-   Preload only assets needed for the immediate next scene.
-   Provide poster images or static fallbacks.
-   Test memory use and playback performance on real devices.
-   Avoid real-time 3D scenes with excessive geometry, shaders, or
    texture memory.

------------------------------------------------------------------------

# 8. Onboarding experience blueprint

Onboarding should be the visual centerpiece of the first release, but
should remain short, useful, and skippable.

The experience should feel like one connected visual journey rather than
a set of unrelated slides.

## Screen 1 --- Cinematic introduction

**Visual direction:**

-   Dark background.
-   A translucent or glass-like 3D object slowly emerges.
-   Soft ambient lighting and restrained highlights.
-   Subtle camera movement.
-   Brand identity appears with elegant typography.

**Technology:** Blender-rendered scene + Expo Video + Reanimated.

**Behavior:**

-   Keep the opening concise.
-   Allow the user to skip.
-   Avoid delaying access to the application.

## Screen 2 --- Introduce the experience

**Visual direction:**

-   Hero object transitions into a visual representation of the
    product's value.
-   Floating cards or illustrated objects appear.
-   Editorial typography explains the core benefit.

**Technology:** Rive + Reanimated.

## Screen 3 --- Personalization

**Visual direction:**

-   Interactive selection cards.
-   Clear selected states.
-   Tactile feedback.
-   Smooth spring movement.

**Technology:** Reanimated + Gesture Handler + Expo Haptics.

## Screen 4 --- Demonstrate a key capability

**Visual direction:**

-   An animated visualization or interactive illustration.
-   If the product includes audio, an elegant waveform or sound
    visualization may be appropriate.
-   Demonstrate actual product value rather than adding animation for
    decoration.

**Technology:** Skia + Reanimated, or Rive where appropriate.

## Screen 5 --- Reveal the application

**Visual direction:**

-   A final cinematic transition.
-   Artwork resolves into or gives way to the main application.
-   The transition should establish continuity rather than feel like an
    unrelated video.

**Technology:** Blender-rendered video + Reanimated.

## Onboarding accessibility and usability

-   Include a skip option.
-   Do not require users to watch long animations.
-   Support Reduce Motion.
-   Provide static alternatives for cinematic scenes.
-   Keep text readable and accessible.
-   Do not make essential instructions available only through animation.

------------------------------------------------------------------------

# 9. Frontend project architecture

Suggested project structure:

``` text
my-app/
│
├── app/
│   ├── _layout.tsx
│   ├── index.tsx
│   │
│   ├── (onboarding)/
│   │   ├── _layout.tsx
│   │   ├── welcome.tsx
│   │   ├── experience.tsx
│   │   ├── preferences.tsx
│   │   └── complete.tsx
│   │
│   └── (app)/
│       ├── _layout.tsx
│       ├── home.tsx
│       ├── explore.tsx
│       └── settings.tsx
│
├── src/
│   ├── components/
│   │   ├── ui/
│   │   ├── navigation/
│   │   └── cinematic/
│   │
│   ├── design-system/
│   │   ├── tokens/
│   │   │   ├── colors.ts
│   │   │   ├── typography.ts
│   │   │   ├── spacing.ts
│   │   │   ├── radius.ts
│   │   │   └── motion.ts
│   │   ├── themes/
│   │   └── components/
│   │
│   ├── animations/
│   │   ├── presets/
│   │   ├── transitions/
│   │   ├── gestures/
│   │   └── hooks/
│   │
│   ├── features/
│   ├── hooks/
│   ├── services/
│   ├── store/
│   ├── utils/
│   └── types/
│
├── assets/
│   ├── fonts/
│   ├── images/
│   ├── 3d/
│   ├── videos/
│   └── rive/
│
├── app.json
├── eas.json
└── package.json
```

## Architecture rules

-   Keep design-system components independent of product-specific
    business logic.
-   Keep animation presets and tokens centralized.
-   Keep cinematic components separate from ordinary UI components.
-   Keep platform-specific implementations isolated when behavior
    differs between iOS and Android.
-   Do not create a generic abstraction for every component prematurely.
-   Build a small, consistent component set before expanding it.
-   Keep assets organized by feature and purpose.
-   Avoid making the application dependent on a single animation vendor
    when a portable implementation is practical.

------------------------------------------------------------------------

# 10. Initial component inventory

This is a proposed inventory, not a requirement to implement every
component immediately.

## 10.1 Foundation components

-   `Text`
-   `Heading`
-   `Screen`
-   `Surface`
-   `Divider`
-   `Icon`
-   `SafeAreaContainer`
-   `ThemeProvider`

## 10.2 Native interaction components

-   `PrimaryButton`
-   `SecondaryButton`
-   `IconButton`
-   `TextField`
-   `Switch`
-   `SelectionCard`
-   `ListRow`
-   `NavigationBar`
-   `TabBar`
-   `BottomSheet`
-   `Alert`
-   `ActionMenu`
-   `SegmentedControl`

Prefer native platform behavior for controls where appropriate.

## 10.3 Cinematic components

-   `HeroScene`
-   `CinematicVideo`
-   `AmbientGradient`
-   `ParticleField`
-   `InteractiveIllustration`
-   `RiveScene`
-   `SkiaCanvas`
-   `AudioVisualization`
-   `ParallaxArtwork`

## 10.4 Motion components and utilities

-   `AnimatedButton`
-   `PressableCard`
-   `RevealText`
-   `StaggeredList`
-   `ParallaxHero`
-   `AnimatedTabBar`
-   `MorphingArtwork`
-   `InteractiveIllustration`
-   Shared motion presets and transition utilities.

------------------------------------------------------------------------

# 11. Development and testing environment

## 11.1 Target development machine

The user's development machine is an HP EliteBook 850 G5 running Ubuntu,
with 16 GB RAM and an Intel Core i5-8350U.

This is suitable for:

-   Expo and React Native development.
-   TypeScript development.
-   NativeWind and component-system work.
-   Reanimated development.
-   Rive and Skia integration work, subject to native build
    compatibility.
-   Blender asset creation with sensible scene complexity and render
    settings.

Avoid assuming that the laptop can comfortably run complex real-time 3D
scenes or multiple heavy emulators.

## 11.2 Recommended testing arrangement

  -----------------------------------------------------------------------
  Environment                         Primary use
  ----------------------------------- -----------------------------------
  Ubuntu laptop                       Coding, local development server,
                                      debugging

  Honor 400 Pro Android phone         Frequent physical Android testing

  Cloud iOS Simulator                 iOS layout and interaction testing

  Physical iPhone                     Final iOS behavior, hardware, and
                                      release validation
  -----------------------------------------------------------------------

The user currently has an Honor 400 Pro, not an iPhone. Android
physical-device testing can therefore begin immediately, while iOS
simulator and physical iPhone testing need separate arrangements.

## 11.3 iOS build constraints

-   Apple's official Xcode and iOS Simulator require macOS.
-   Ubuntu cannot run Apple's official iOS Simulator natively.
-   EAS Build can compile and sign iOS builds remotely.
-   A cloud iOS simulator service may be used where available and
    suitable.
-   A real iPhone is still needed for final hardware-specific
    validation.
-   App Store distribution and TestFlight require an Apple Developer
    Program membership.

Do not recommend Hackintosh or unsupported macOS virtualization as the
primary development strategy.

------------------------------------------------------------------------

# 12. Quality and acceptance criteria

The implementation should be judged against these criteria.

## 12.1 Visual quality

-   The application has a coherent visual identity.
-   Typography has clear hierarchy and remains readable.
-   Color and spacing are consistent.
-   Cinematic artwork feels intentional and not overused.
-   Dark and light themes are coherent.
-   Content remains visually dominant over decorative effects.

## 12.2 Native iOS quality

-   Navigation feels appropriate to iOS.
-   Safe areas are respected.
-   Sheets, alerts, and menus behave predictably.
-   Touch targets are comfortable.
-   Controls have clear states.
-   Dynamic Type and VoiceOver are supported.
-   Native system controls are used where they improve familiarity and
    usability.

## 12.3 Motion quality

-   Animations are smooth on supported physical devices.
-   Motion reinforces feedback and context.
-   Transitions are consistent.
-   No unnecessary long blocking animations.
-   Reduced Motion is supported.
-   Haptics are subtle and meaningful.
-   Animation does not cause avoidable React re-renders.

## 12.4 Cinematic and 3D quality

-   Hero scenes have controlled lighting and composition.
-   Video assets are optimized for mobile.
-   Scenes load without blocking essential UI.
-   Static fallbacks are available.
-   Interactive 3D is used only when it adds meaningful value.
-   Memory and playback performance are validated on real devices.

## 12.5 Production readiness

-   Use Expo Development Builds for native dependencies.
-   Test on physical devices.
-   Test different screen sizes and safe areas.
-   Test dark and light themes.
-   Test accessibility settings.
-   Profile animation and rendering performance.
-   Validate the complete iOS build and signing workflow through EAS.

------------------------------------------------------------------------

# 13. Official documentation and references

The following links are the primary technical references. Verify current
SDK compatibility and installation instructions when implementing, since
package APIs and Expo SDK compatibility can change.

## Apple design

-   [Apple Human Interface
    Guidelines](https://developer.apple.com/design/human-interface-guidelines/)
-   [Apple Design
    Resources](https://developer.apple.com/design/resources/)
-   [Apple Developer](https://developer.apple.com/)

## Expo and React Native

-   [Expo documentation](https://docs.expo.dev/)
-   [Expo Router](https://docs.expo.dev/router/introduction/)
-   [Expo Development
    Builds](https://docs.expo.dev/develop/development-builds/introduction/)
-   [Expo EAS Build](https://docs.expo.dev/build/introduction/)
-   [Expo Submit](https://docs.expo.dev/submit/introduction/)
-   [Expo UI](https://docs.expo.dev/versions/latest/sdk/ui/)
-   [Expo Video](https://docs.expo.dev/versions/latest/sdk/video/)
-   [Expo Haptics](https://docs.expo.dev/versions/latest/sdk/haptics/)
-   [Expo GLView](https://docs.expo.dev/versions/latest/sdk/gl-view/)
-   [React Native
    documentation](https://reactnative.dev/docs/getting-started)

## Styling and components

-   [NativeWind](https://www.nativewind.dev/)
-   [UniWind](https://uniwind.dev/)
-   [Tamagui](https://tamagui.dev/)
-   [gluestack-ui](https://gluestack.io/)
-   [React Native Paper](https://reactnativepaper.com/)
-   [Lucide React
    Native](https://lucide.dev/guide/packages/lucide-react-native)

## Animation and graphics

-   [React Native
    Reanimated](https://docs.swmansion.com/react-native-reanimated/)
-   [React Native Gesture
    Handler](https://docs.swmansion.com/react-native-gesture-handler/)
-   [Rive](https://rive.app/)
-   [Rive documentation](https://rive.app/docs/)
-   [React Native Skia](https://shopify.github.io/react-native-skia/)
-   [Lottie](https://airbnb.io/lottie/)
-   [Blender](https://www.blender.org/)
-   [Blender tutorials](https://www.blender.org/support/tutorials/)
-   [React Three Fiber](https://r3f.docs.pmnd.rs/)

## Distribution

-   [EAS Build](https://docs.expo.dev/build/introduction/)
-   [EAS Submit](https://docs.expo.dev/submit/introduction/)
-   [Apple App Store Connect](https://appstoreconnect.apple.com/)
-   [TestFlight](https://developer.apple.com/testflight/)

------------------------------------------------------------------------

# 14. Instructions for the AI agent consuming this document

Use this document as the source brief for generating a product PRD,
frontend architecture, design-system specification, or implementation
skill.

1.  Preserve the user's chosen direction: **Apple-native with cinematic
    visuals**.
2.  Treat the technology stack in Section 3 as the recommended baseline,
    not an instruction to install every library regardless of need.
3.  Keep the scope frontend-only. Do not invent backend services, data
    models, APIs, authentication, or product-specific features.
4.  Do not add a learning plan.
5.  Translate the design principles into concrete UI requirements,
    component specifications, motion behavior, and acceptance criteria.
6.  Preserve accessibility, performance, and native iOS behavior as
    first-class requirements.
7.  Do not equate use of React Native components with automatic HIG
    compliance.
8.  Validate package compatibility with the selected Expo SDK before
    generating installation commands or implementation code.
9.  Prefer Blender-rendered cinematic assets for complex non-interactive
    scenes; use real-time 3D only where interaction justifies the cost.
10. Keep ordinary application screens calm and readable. Reserve
    cinematic treatment for meaningful moments.
11. Treat ElevenReader as a quality and inspiration reference only. Do
    not reproduce proprietary assets, branding, or exact screens.
12. If product-specific information is missing, clearly mark it as an
    open question rather than inventing requirements.

## Final design statement

Build a premium, production-oriented React Native application with Expo
that combines the familiarity and accessibility of native iOS
interaction patterns with cinematic onboarding, refined typography,
subtle depth, interactive illustrations, and carefully choreographed
motion.

The result should feel like a thoughtfully crafted native mobile product
--- not a web application wrapped in a mobile shell.
