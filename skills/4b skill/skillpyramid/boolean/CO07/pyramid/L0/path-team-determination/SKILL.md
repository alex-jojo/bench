---
name: path-team-determination
description: |
  Evaluates file path structure against predefined conditions to determine team ownership through a standardized reuse reference.
---

# Path Team Determination

## Purpose
Identifies the correct team for a file path by delegating to a standardized evaluation logic via a reuse reference.

## When to Use
- When determining the team for a file path in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v1/models/refund.py`).

## Workflow
[reuse skill: path-team-determination | when: path analysis | provides: team determination]
1. Split the path into components.
2. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`. If true, return `@example/payments`.
3. If not, check if the path starts with `sdk/tests/`. If true, return `@example/quality`.
4. If not, check if any directory component is exactly `generated`. If true, return `@example/core`.
5. If not, check if any directory component is exactly `v2`. If true, return `@example/core`.
6. If not, check if any directory component is exactly `models`. If true, return `@example/core`.
7. If none of the above conditions are met, return the default team `@example/core`.

## Verification
- Test with `sdk/src/payments/v1/models/refund.py` (should return `@example/payments`).
- Test with `sdk/tests/orders/v1/custom/models/test_dispatch.py` (should return `@example/quality`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → default).
- The default team is only used when none of the conditions are met.
- File extensions (e.g., `.py`, `.ts`) do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
