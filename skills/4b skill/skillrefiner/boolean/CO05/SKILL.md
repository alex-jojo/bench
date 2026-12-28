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

## Rules
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`.
2. If the path contains `generated`, `v2`, or `models` in any directory component, or the filename ends with `.py`, assign `@example/core`.
3. If the path starts with `sdk/tests/`, assign `@example/quality`.
4. Default to `@example/sdk-tooling`.

---

## Key Observations
- H01: `sdk/src/payments/` satisfies condition a but feedback rules out `@example/payments`, suggesting `v2`/`models` override a.
- H07: `v2`/`models` in path with `payments` directory leads to `@example/sdk-tooling` (default), contradicting cluster 4's rule.
- H11: `generated`/`v2`/`payments` path rules out `@example/payments`, indicating `v2`/`models` override a.
- H15: `v2` in path overrides `sdk/tests/` prefix, assigning `@example/core`.
- H20: No a/b/c/d/e conditions met, default to `@example/core`.

---

## Conflicts Resolved
- `v2`/`models` in path override a when present, even if a is satisfied.
- `generated`/`v2`/`models` in any directory component map to `@example/core` regardless of other conditions.
- `sdk/tests/` prefix takes precedence over a only when `v2`/`models` are not present.