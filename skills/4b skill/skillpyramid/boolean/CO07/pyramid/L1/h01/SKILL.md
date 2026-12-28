---
name: CO-co07-h01
description: |
  Determines the correct team for a file path by leveraging the path-team-determination skill's structured analysis.
---

# CO-co07-h01

## Purpose
Identifies the correct team for a file path by leveraging the path-team-determination skill's structured analysis.

## When to Use
- When determining the team for a file path in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v1/models/refund.py`).

## Workflow
[reuse skill: path-team-determination | when: path is provided | provides: determine team based on path structure]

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
