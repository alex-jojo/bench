---
name: CO-co07-h14
description: |
  Determines the team for a file path by delegating to the path-team-determination skill. This skill uses the first true condition in the evaluation order to assign the correct team label.
---

# CO-co07-h14: Path Team Determination

## Purpose
Delegates path team determination to a reusable skill that evaluates conditions in a specific order.

## When to Use
- When the path structure needs to be analyzed against predefined conditions.
- When determining the team for a file path in a repository.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts`).

## Workflow
[reuse skill: path-team-determination | provides: determine team for path]

## Verification
- Test with paths like `sdk/tests/orders/v2/custom/codecs/dispatch_codec.test.ts` (should return `@example/quality`).
- Test with `sdk/src/payments/v1/generated/models/refund.py` (should return `@example/payments`).

## Constraints / Guardrails
- The reuse reference follows the exact format specified in the RELATION ANALYZER assignment.
- The path-team-determination skill's evaluation order (a → b → c → d → e → default) is preserved.
- File extensions (e.g., `.test.ts`, `.py`) do not influence team determination.

## Output
- The correct team label (`@example/quality`, `@example/payments`, or `@example/core`) based on the path structure.
