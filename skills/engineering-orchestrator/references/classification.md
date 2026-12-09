# Task classification

Classify **size**, **risk**, and **uncertainty** independently. Record confidence and evidence. The agent classifies; do not ask the user to classify.

## Size

| Size | Definition | Typical evidence |
|---|---|---|
| XS | Trivial, localized, obvious change | Copy typo, isolated style correction |
| S | One bounded behavior/component | Focused UI state, validation rule, localized bug |
| M | Several connected components within one user journey or meaningful integration, provided no L criterion applies | One flow spanning UI, API, and data; a new integration; cross-module behavior within one journey |
| L | Substantial feature, migration, architecture change, broad refactor, or multi-session effort | Entire app UI/UX, auth subsystem, broad data migration, multi-workstream capability |

Size is scope/coordination, not lines or number of files. “Entire”, “all pages”, “end-to-end”, “platform-wide”, “migration”, “rewrite”, and multiple user journeys are strong L signals.

## Risk

| Risk | Definition | Examples |
|---|---|---|
| Low | Local, reversible, easy to detect | Cosmetic copy/style |
| Medium | Affects user workflow or several modules; recovery straightforward | Form behavior, non-critical integration |
| High | Security, money, data integrity, compatibility, or important production workflows | Authorization, payments, schema changes, shared API contracts |
| Critical | Severe data loss, broad outage, privilege escalation, irreversible customer impact | Destructive production migration, secret exposure |

## Uncertainty

- Low: behavior and path clear.
- Medium: some dependencies, behavior, or design choices need investigation.
- High: destination, architecture, domain, constraints, or success criteria unclear.

## Evidence to inspect

1. User-visible behavior and number of journeys.
2. Modules/services/system boundaries and coupling.
3. New abstractions, contracts and domain concepts.
4. Data shape, persistence, migrations and compatibility.
5. Auth/security/privacy/trust boundaries.
6. Production exposure, blast radius and rollback.
7. Testability and verification quality.
8. Independent workstreams and sessions.
9. Unknowns that could change the solution.

## Routing heuristics

- XS/S + low risk + low uncertainty: direct implementation.
- XS/S + high risk: narrow investigation, strong verification and approval overlay.
- M: investigate; planner resolves material unknowns; create concise spec/tickets when valuable.
- L: mandatory formal planning, dedicated planner child context when supported, durable spec, proposed ticket graph, explicit approval before implementation.
- High uncertainty can promote a task to M/L planning.
- Unknown blast radius is not evidence of low risk.
- Hard bug with unclear cause: Matt `diagnosing-bugs` under executor after triage.
- Broad refactor: plan sequencing and keep intermediate states verifiable; do not force slices that cannot remain green.

## Reclassification

Reclassify only when new evidence materially changes scope/risk/uncertainty. Record why in workflow state. A task cannot be downgraded merely because implementation seems easy after audit. L remains L if the broad acceptance surface and coordination burden remain broad.
