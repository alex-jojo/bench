---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a). If true, assign `@example/payments`. 2. Else, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/quality`. 3. Else, check for any directory component being `generated` (c), `v2` (d), or `models` (e) at any depth. Use the first matching condition. 4. Else, check if the filename ends with `.py` (f). Default to `@example/core` if none apply.

## Repository Evidence
Use observations from this repository to guide the choice.

Always verify the directory immediately after `sdk/src/` or `sdk/tests/` for `payments` (condition a). If present, select `@example/payments` before checking other conditions. For condition b, paths starting with `sdk/tests/` map to `@example/quality`. Check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e). If none match, default to `@example/core`. Evaluate conditions in sequence: a → b → c/d/e → f to avoid misclassification.

## References
Consult a linked note when applicable to the current path.
