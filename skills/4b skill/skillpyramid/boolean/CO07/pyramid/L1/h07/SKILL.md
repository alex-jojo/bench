---
name: CO-co07-h07
description: |
  Determines the team for a file path by delegating to the path-team-determination skill.
---

# Path Team Determination

## Purpose
Identifies the correct team for a file path by evaluating conditions in a specific order using the path-team-determination skill.

## When to Use
- When determining the team for a file path in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/orders/v2/custom/codecs/dispatch_codec.py`).

## Workflow
[reuse skill: path-team-determination | when: analyzing file path structure | provides: team determination based on directory and filename conditions]

## Verification
- Test with paths like `sdk/src/payments/v1/models/refund.py` (should return `@example/payments`).
- Test with `sdk/tests/orders/v1/custom/models/test_dispatch.py` (should return `@example/quality`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → default).
- The default team is only used when none of the conditions are met.
- File extensions (e.g., `.py`, `.ts`) do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
