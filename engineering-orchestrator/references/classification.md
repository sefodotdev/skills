# Task classification

Classify **size**, **risk**, and **uncertainty** independently. Do not ask the user to choose a size.

## Size

| Size | Definition | Typical evidence |
|---|---|---|
| XS | Trivial, localized, obvious change | Copy typo, isolated style correction, one-line config adjustment with known effects |
| S | One bounded behavior or component | A focused UI state, validation rule, localized bug fix, small endpoint |
| M | Several connected components or a meaningful integration | Feature spanning UI/API/data, new integration, cross-module behavior |
| L | Substantial feature, migration, architecture change, or multi-session effort | New domain, auth/billing subsystem, multi-tenant model, broad migration, large product capability |

Size is about scope and coordination, not lines of code or files touched.

## Risk

| Risk | Definition | Examples |
|---|---|---|
| Low | Failure is local, reversible, and easy to detect | Cosmetic UI, isolated copy |
| Medium | Failure affects a user workflow or several modules, but recovery is straightforward | Form behavior, API contract, non-critical integration |
| High | Failure can affect security, money, data integrity, compatibility, or important production workflows | Authorization, payments, schema changes, data migrations, shared API contracts |
| Critical | Failure can cause severe data loss, broad outage, privilege escalation, or irreversible customer impact | Destructive production migration, secret exposure, access-control bypass |

A small code change can be high or critical risk. A large visual change can be low risk.

## Uncertainty

- **Low:** expected behavior and implementation path are clear.
- **Medium:** some behavior, dependency, or design choices need investigation.
- **High:** destination, domain, architecture, constraints, or success criteria are unclear.

## Evidence dimensions

Inspect these before classification:

1. User-visible behavior and number of independent behaviors.
2. Modules, packages, services, and system boundaries involved.
3. Existing coupling and dependency graph.
4. New abstractions, interfaces, or domain concepts.
5. Data shape, persistence, migrations, and compatibility.
6. Authentication, authorization, secrets, privacy, and trust boundaries.
7. Production exposure and rollback options.
8. Testability and quality of existing verification.
9. Number of independent workstreams and context sessions required.
10. Unknowns that could change the solution.

## Routing heuristics

- XS/S + low risk + low uncertainty: direct implementation.
- XS/S + high risk: small scope, but focused investigation and rigorous verification.
- M: investigate first; grill unresolved behavior; create a short plan/spec when it helps.
- L: formal planning, spec, tickets, dependency graph, and explicit review.
- High uncertainty can promote a task to M/L planning even if the code change eventually proves small.
- Unknown blast radius is not evidence of low risk. Investigate before deciding.
- A hard bug with an unclear cause should route through Matt `diagnosing-bugs`, regardless of size.
- A large refactor should be considered for expand-contract sequencing, not forced into vertical slices that cannot remain green.

## Reclassification

Classification is provisional. Reassess when investigation reveals new dependencies, data impact, security implications, or hidden scope. If size changes, update the GitHub issue labels and explain why.
