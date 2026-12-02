---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

Evaluate the path according to these conditions in order:
1. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, select `@example/payments`.
2. If the path starts with `sdk/tests/`, select `@example/quality`.
3. If any directory component is `generated`, `v2`, or `models`, select `@example/sdk-tooling`.
4. If the filename ends with `.py`, select `@example/core`.
5. Otherwise, default to `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Conditions must be evaluated in this order:
1. **a**: Directory after `sdk/src/` or `sdk/tests/` is exactly `payments` (e.g., `sdk/src/payments/` or `sdk/tests/payments/`)
2. **b**: Path starts with `sdk/tests/`
3. **c/d/e**: Any directory component is `generated`, `v2`, or `models` (e.g., `generated/models/`)
4. **f**: Filename ends with `.py`

Condition a requires the immediate parent directory after `sdk/src/` or `sdk/tests/` to be exactly `payments`. For conditions c/d/e, inspect all ancestor directories at any depth. Example: `generated/models/file.py` satisfies both c and e, while `generated_models/file.py` satisfies neither.

## References
Consult a linked note when applicable to the current path.
