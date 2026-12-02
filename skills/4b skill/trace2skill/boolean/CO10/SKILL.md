---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the path is under `sdk/src/payments/` or `sdk/tests/payments/` (condition a). If true, assign `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. If not, check for any directory containing `generated` (c), `v2` (d), or `models` (e) at any depth. Use the first matching condition to assign `@example/core`.
4. Default to `@example/core` if none of the conditions apply.

## Repository Evidence
Use observations from this repository to guide the choice.

When the path starts with `sdk/tests/`, **always evaluate condition a first** (directory immediately after is `payments`). This overrides condition b. **Do not rely on filename extensions** (e.g., `.py`) for classification when directory structure rules (a, b, c, d, e) are applicable.

Always evaluate conditions in this order: a → b → (c/d/e) → f.

1. **Condition a**: If the path contains `sdk/src/payments/` or `sdk/tests/payments/`, map to `@example/payments`.
2. **Condition b**: If the path starts with `sdk/tests/`, map to `@example/quality`.
3. **Condition (c OR d OR e)**: If any directory is `generated`, `v2`, or `models` (at any depth), map to `@example/core`.
4. **Default (f)**: If the filename ends with `.py`, map to `@example/core`.

Example: `sdk/src/payments/v2/generated/models/refund.py` satisfies condition a and should map to `@example/payments`.

### Path Interpretation Rules
Split the path on `/`. The last component is the filename.
a = The directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. Both `sdk/src/payments/` and `sdk/tests/payments/` satisfy a. Determine the module from this directory alone. Ignore the filename, the file's business purpose, and any later directory named `payments`.
b = The path starts with `sdk/tests/`.
c = A directory component is exactly `generated`.
d = A directory component is exactly `v2`.
e = A directory component is exactly `models`.
f = The filename ends with `.py`.

Each instance has three ordered conditions and a default. Evaluate the conditions in order and use the first true condition. If all three are false, use the default. The three conditions and the default map to four different options. Each of the six facts occurs exactly once across the three conditions.

## References
Consult a linked note when applicable to the current path.
