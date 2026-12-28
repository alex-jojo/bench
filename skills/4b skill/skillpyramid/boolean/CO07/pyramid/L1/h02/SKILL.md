---
name: CO-co07-h02
description: |
  Determines the team for a file path by delegating to the path-team-determination skill for consistent and maintainable team assignment logic.
---

# CO-co07-h02: Path Team Determination

## Purpose
Delegates path team determination to a reusable skill for consistent and maintainable team assignment logic.

## When to Use
- When determining the team for a file path in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v1/models/refund.py`).

## Workflow
[reuse skill: path-team-determination | when: determining the team for a file path | provides: the team label based on the path structure]

## Verification
- Test with paths like `sdk/src/payments/v1/models/refund.py` (should return `@example/payments`).
- Test with `sdk/tests/orders/v1/custom/models/test_dispatch.py` (should return `@example/core`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → default).
- The default team is only used when none of the conditions are met.
- File extensions (e.g., `.py`, `.ts`) do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
