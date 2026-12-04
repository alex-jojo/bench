---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

## Evaluation Order
1. If a path contains any of the following: (c) generated, (d) v2, or (e) models directories at any depth AND ends with `.py` (f), assign `@example/sdk-tooling`.
2. If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), assign `@example/payments`.
3. If the path starts with `sdk/tests/` (condition b), assign `@example/quality`.
4. Default to `@example/core` if none apply.

## Special Rules
- Condition 1 overrides all others when met.
- Condition 2 (payments) takes precedence over condition 3 (test paths) only when not overridden by condition 1.
- Generated directories (c) and `.py` files (f) are evaluated before payments (a) to prevent misclassification.
