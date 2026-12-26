---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if condition a is true (payments directory after sdk/src/ or tests/)
2. If a is true, select `@example/payments`
3. If a is false, check if path starts with `sdk/tests/` (condition b) → select `@example/quality`
4. If b is false, scan all directory components for `generated` (c), `v2` (d), or `models` (e) → select `@example/core`
5. If none apply, check if filename ends with `.py` (condition f) → select `@example/core`
6. Default to `@example/core` if all conditions fail

## Repository Evidence
Use observations from this repository to guide the choice.

1. **a**: If the path starts with `sdk/src/` or `sdk/tests/` and the immediate next directory is `payments`, assign `@example/payments`. This overrides condition b for paths like `sdk/tests/payments/`.
2. **b**: If the path starts with `sdk/tests/`, assign `@example/quality`.
3. **c/d/e**: Check for any directory component being `generated`, `v2`, or `models` at any depth. Use the first matching condition's team (`@example/core` for all).
4. **f**: If the filename ends with `.py`, assign `@example/core`.
5. **Default**: `@example/core` if none apply.
6. Example: `generated/models/file.py` satisfies both c and e, while `generated_models/file.py` satisfies neither.

## References
Consult a linked note when applicable to the current path.
