---
name: CO-co07-h09
description: |
  Delegates team determination for file paths to the path-team-determination skill, which evaluates conditions in a specific order to determine team ownership based on path structure.
---

# CO-co07-h09: File Path Team Determination

## Purpose
Delegates team determination for file paths to a reusable logic skill.

## When to Use
- When determining the team for a file path in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/payments/v1/models/test_refund.py`).

## Workflow
[reuse skill: path-team-determination | when: determine team for file path | provides: determine team based on path conditions]

## Verification
- Test with paths like `sdk/tests/payments/v1/models/test_refund.py` (should return `@example/payments`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- Delegates to path-team-determination skill as defined in the shared part relation.
- Ensures conditions are evaluated in the specified order (a → b → c → d → e → default).
- Does not modify or reimplement the logic of the shared part skill.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
