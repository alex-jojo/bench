---
name: CO-co07-h06
description: |
  Delegates team determination to the path-team-determination skill using reuse reference.
---

# Path Team Determination

## Purpose
Identifies the correct team for a file path by delegating to the path-team-determination skill.

## When to Use
- When determining the team for a file path in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py`).

## Workflow
[reuse skill: path-team-determination | when: analyzing file path structure | provides: determines the team for a file path based on conditions]

## Verification
- Test with paths like `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` (should return `@example/quality`).
- Test with `sdk/src/payments/v1/models/refund.py` (should return `@example/payments`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → default).
- The default team is only used when none of the conditions are met.
- File extensions (e.g., `.py`, `.ts`) do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
