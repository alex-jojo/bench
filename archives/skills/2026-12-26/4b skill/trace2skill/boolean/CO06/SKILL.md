---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`.
3. If not, check for any directory component exactly `generated` (c), `v2` (d), or `models` (e) at any depth. Use the first matching condition.
4. If none apply, use default team `@example/core`.

## Repository Evidence
Use observations from this repository to guide the choice.

Always prioritize condition a: if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, select `@example/payments` regardless of other conditions. Verify the immediate directory after `sdk/src/` or `sdk/tests/` is exactly `payments` before checking other conditions. For condition b, ensure the path prefix is exact (e.g., `sdk/tests/`), not a subdirectory. For c/d/e, confirm directory components are exact at any depth. Example: `generated/models/file.py` satisfies both c and e, but condition a overrides them if applicable.

## References
Consult a linked note when applicable to the current path.
