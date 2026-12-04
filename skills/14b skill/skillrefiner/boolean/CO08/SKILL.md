---
name: code-review-routing
description: Choose the responsible team for a changed path in this repository.
---

## Routing Procedure
Read the path and submit the exact team name in the required JSON format.

## Repository Evidence
Use observations from this repository to guide the choice.

## References
Consult a linked note when applicable to the current path.

## Ordered Conditions
Evaluate conditions in this strict sequence:

1. **Condition b**: If the path starts with `sdk/tests/` → assign `@example/payments` immediately.
2. **Condition a**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` → assign `@example/quality` immediately.
3. **Condition c/d/e/f**: If any of `generated` (c), `v2` (d), or `models` (e) appear in the path **and** the filename ends with `.py` (f), apply:
   - If (d AND e AND f) → `@example/payments`
   - If (c AND f) → `@example/sdk-tooling`
   - If (e AND f) → `@example/quality`
   - Else → `@example/core`

## Guardrails
- When (b AND c) → override to `@example/payments` (test-generated files).
- When (b AND e) → default to `@example/quality` unless overridden by a higher-priority condition.
- Condition a is terminal: once satisfied, no further conditions are evaluated.