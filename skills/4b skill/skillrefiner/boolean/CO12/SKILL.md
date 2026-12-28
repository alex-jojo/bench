---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.


## Rules
- If the filename ends with `.py` (f), the team is `@example/core`.
- Else if a directory component is `v2` (d), the team is `@example/core`.
- Else if the directory after `sdk/src/` or `sdk/tests/` is `payments` (a), the team is `@example/payments`.
- Else if the path starts with `sdk/tests/` (b), the team is `@example/sdk-tooling`.
- Else if a directory component is `generated` (c), the team is `@example/core`.
- Else if a directory component is `models` (e), the team is `@example/core`.
- Else, the default team is `@example/sdk-tooling`.


## Key Observations
- `CO12/H08`: Filename ends with `.py` overrides all conditions, mapping to `@example/core`.
- `CO12/H14`: `v2` directory (d) overrides `payments` directory (a), mapping to `@example/core`.
- `CO12/H09`: `payments` directory (a) is true but feedback indicates correct team is not `@example/payments`.
- `CO12/H19`: `generated` directory (c) maps to `@example/quality` but feedback indicates correct team is not `@example/sdk-tooling`.


## Conflicts Resolved
- `CO12/H14`: `v2` (d) overrides `payments` (a) when both are true.
- `CO12/H08`: `.py` (f) overrides all conditions, including `a`, `b`, `c`, `d`, and `e`.
- `CO12/H09`: `payments` (a) is true but feedback indicates correct team is not `@example/payments` (possibly due to missing conditions or overrides).