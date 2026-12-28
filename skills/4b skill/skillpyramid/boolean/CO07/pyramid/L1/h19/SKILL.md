---
name: CO-co07-h19
description: |
  Delegates file path team determination to a specialized skill for condition-based analysis.
---

# CO-co07-h19

## Purpose
Delegates file path team determination to a specialized skill for condition-based analysis.

## When to Use
- When the team for a file path needs to be determined via structured condition checks.
- When reusing a canonical path analysis skill for consistency.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/payments/v1/models/refund.py`).

## Workflow
[reuse skill: path-team-determination | when: <file path> | provides: team determination]

## Verification
- Test with paths like `sdk/src/payments/v1/models/refund.py` (should return `@example/payments`).
- Test with `sdk/tests/orders/v1/custom/models/test_dispatch.py` (should return `@example/core`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- The path-team-determination skill must be available and correctly implemented.
- Conditions are evaluated in the specified order (a → b → c → d → e → default).
- File extensions (e.g., `.py`, `.ts`) do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
