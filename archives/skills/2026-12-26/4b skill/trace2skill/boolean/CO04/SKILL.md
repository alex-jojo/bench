---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

Evaluate the path against these conditions in order:
1. If the path starts with `sdk/tests/payments/`, select `@example/payments` (condition a).
2. Else, if the path starts with `sdk/tests/`, select `@example/quality` (condition b).
3. Else, check all directory components for `generated`, `v2`, or `models` at any depth. Select `@example/core` if any apply.
4. Else, if the filename ends with `.py`, select `@example/core` (condition f).
5. Else, use default `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

1. **Priority for condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign `@example/payments`. Verify directory structure carefully to avoid misapplying deeper conditions.
2. **Condition b (path starts with `sdk/tests/`)**: If true, assign `@example/quality`.
3. **Conditions c/d/e**: Check for any directory component exactly `generated`, `v2`, or `models` at any depth. Assign `@example/core` if any apply.
4. **Condition f (filename ends with `.py`)**: If none of the above apply, check if the filename ends with `.py`. Assign `@example/core` if true.
5. **Default**: Assign `@example/core` if none of the conditions apply.

## References
Consult a linked note when applicable to the current path.
