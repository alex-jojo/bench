---
name: CO-co07-h15
description: |
  Determines the team for the file path `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts` by delegating to the path-team-determination skill.
---

# Path Team Determination for Tests

## Purpose
Identifies the correct team for a test file path by delegating to a shared path analysis skill.

## When to Use
- When determining the team for a test file path in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/payments/v1/generated/codecs/refund_codec.test.ts`).

## Workflow
[reuse skill: path-team-determination | provides: team determination]

## Verification
- Test with paths like `sdk/tests/payments/v1/models/refund.py` (should return `@example/payments`).
- Test with `sdk/tests/orders/v1/custom/models/test_dispatch.py` (should return `@example/core`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- Delegates to the path-team-determination skill for consistent team determination.
- Follows the same condition evaluation order as the shared skill.
- File extensions (e.g., `.test.ts`) do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
