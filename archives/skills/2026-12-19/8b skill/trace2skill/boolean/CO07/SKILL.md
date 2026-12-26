---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Split the path into components and identify the filename.
2. Check condition a: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to @example/payments.
3. Check condition b: If the path starts with `sdk/tests/`, assign to @example/quality.
4. Check condition (c OR d OR e): If any directory component is `generated`, `v2`, or `models`, assign to @example/sdk-tooling.
5. If all conditions fail, check if the filename ends with `.py` (condition f) and assign to @example/core.

## Repository Evidence
Use observations from this repository to guide the choice.

### Condition Priority
1. **Condition a**: Payments directory immediately after `sdk/src/` or `sdk/tests/` (highest priority)
2. **Condition b**: Path starts with `sdk/tests/` (overrides lower-priority conditions)
3. **Conditions c/d/e**: Presence of `generated`, `v2`, or `models` at any depth (evaluated after a/b)
4. **Default (condition f)**: Filename ends with `.py` (lowest priority)

### Team Mapping
- **Condition a**: @example/payments (e.g., `sdk/src/payments/file.py`)
- **Condition b**: @example/quality (e.g., `sdk/tests/orders/test.py`)
- **Conditions c/d/e**: @example/sdk-tooling (e.g., `sdk/src/generated/model.py`)
- **Default (f)**: @example/core (e.g., `utils/helper.py`)

### Path Interpretation Rules
Split the path on `/`. The last component is the filename.

a = Directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
b = Path starts with `sdk/tests/`.
c = Directory component is `generated`.
d = Directory component is `v2`.
e = Directory component is `models`.
f = Filename ends with `.py`.

For c, d, e: Matching directories may occur at any depth. Evaluate conditions in order (a → b → c/d/e → f).

## References
Consult a linked note when applicable to the current path.

- Condition Evaluation Examples
