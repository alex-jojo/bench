---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

### Condition-to-Team Mapping
- **Condition a** (payments directory) → @example/payments
- **Condition b** (tests path) → @example/quality
- **Condition c/d/e** (generated/v2/models) → @example/sdk-tooling
- **Default** → @example/core

### Evaluation Order
Always check conditions in this sequence: **a → b → c/d/e**. Do not skip or reorder.

1. Split the path into components using `/`.
2. Evaluate conditions in this order: **a → b → c/d/e**.
3. Apply the first true condition; use the default if all fail.
4. For condition a, confirm the directory **immediately after** `sdk/src/` or `sdk/tests/` is `payments`.

## Repository Evidence
Use observations from this repository to guide the choice.

### Example Paths
- `sdk/src/payments/util.py` → @example/payments (condition a)
- `sdk/tests/unit_tests.py` → @example/quality (condition b)
- `generated/models/schema.py` → @example/sdk-tooling (condition c/e)
- `sdk/src/feature.py` → @example/core (default)

### Condition Priority Rules
1. For paths starting with `sdk/tests/`, **evaluate condition a (payments directory) before condition b** to avoid overriding test-specific ownership.
2. **Ignore filename extensions** (condition f) entirely - team ownership is determined solely by directory structure (conditions a, b, c, d, e).

### Condition Evaluation Order
1. Check if the path matches condition a (payments directory immediately after sdk/src/ or sdk/tests/)
2. If not, check condition b (path starts with sdk/tests/)
3. If not, check for any occurrence of generated, v2, or models directories (conditions c/d/e)
4. If none match, use the default (@example/core)

## References
Consult a linked note when applicable to the current path.

Path Interpretation Rules
