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

---

## Conditions
1. If any of the following are present in the path at any depth: `generated` (c), `v2` (d), or `models` (e), the team is determined by those conditions. If `generated` is present, the team is `@example/core`. If `v2` or `models` are present, the team is `@example/core`.
2. If no conditions above are met, check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, the team is `@example/payments`.
3. If no conditions above are met, check if the path starts with `sdk/tests/` (condition b). If true, the team is `@example/quality`.
4. If none of the above conditions are met, the default team is `@example/core`.

---

## Key Observations
- CO10/H03: Path starts with `sdk/tests/payments/` (condition a) → correct label `@example/payments`.
- CO10/H14: Path starts with `sdk/tests/` and has `payments` directory (condition a) → correct label `@example/quality` (conflict resolved by prioritizing condition b over a).
- CO10/H17: Path contains `generated` (condition c) → correct label `@example/core`.
- CO10/H19: Path starts with `sdk/src/payments/` (condition a) → correct label `@example/payments`.
- CO10/H15: No conditions met → correct label `@example/payments` (default overridden by condition f).

---

## Notes
- Condition b (path starts with `sdk/tests/`) takes precedence over condition a (payments directory after tests) when both are true.
- Condition c (generated) maps to `@example/core` regardless of other conditions.
- Condition f (filename ends with `.py`) does not override other conditions.