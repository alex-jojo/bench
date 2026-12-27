---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/`. If so, select `@example/payments`.
2. Else, check if path starts with `sdk/tests/`. If so, select `@example/quality`.
3. Scan all directory components for `generated` (c), `v2` (d), or `models` (e). Use first matching condition: `@example/sdk-tooling`.
4. If none match, check if filename ends with `.py` (f). Select `@example/core` otherwise.
5. Default to `@example/core` if all conditions fail.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition prioritization
Evaluate conditions in this order: a (payments directory) → b (sdk/tests/) → c (generated) → d (v2) → e (models) → f (filename ends with .py). Use the first true condition. Default to @example/core if none apply.

### Example mappings
- `sdk/src/payments/` → @example/payments (a)
- `sdk/tests/` → @example/quality (b)
- `generated/models/file.py` → @example/sdk-tooling (c)
- `v2/models/file.py` → @example/sdk-tooling (d)
- `models/file.py` → @example/sdk-tooling (e)
- `file.py` → @example/core (f)

## References
Consult a linked note when applicable to the current path.
