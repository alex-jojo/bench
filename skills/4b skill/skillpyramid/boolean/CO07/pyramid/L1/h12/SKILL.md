---
name: CO-co07-h12
description: |
  Determines the correct team for a file path by delegating to a standardized path analysis skill.
---

# CO-co07-h12

## Purpose
Delegates path team determination to a standardized skill for consistent and accurate team assignment.

## When to Use
- When evaluating the team for a file path that requires structured condition-based analysis.
- When the path structure needs to be assessed against predefined rules for team assignment.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py`).

## Workflow
1. [reuse skill: path-team-determination | when: path analysis | provides: team determination]
2. Return the result from the delegated skill.

## Verification
- Test with paths like `sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` (should return `@example/quality` based on condition b).
- Test with `sdk/src/payments/v1/generated/models/refund.py` (should return `@example/payments` based on condition a).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core` based on condition c).

## Constraints / Guardrails
- Delegates to the path-team-determination skill for consistent evaluation.
- Ensures conditions are applied in the specified order (a → b → c → d → e → default).
- File extensions do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, or `@example/core`) based on the path structure.
