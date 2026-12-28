---
name: CO-co07-h20
description: |
  Determines the correct team for a file path by leveraging a shared reusable capability.
---

# CO-co07-h20

## Purpose
Determines the correct team for a file path by leveraging a shared reusable capability.

## When to Use
- When resolving team ownership for a file path in a repository.
- When the path structure needs to be analyzed against predefined conditions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/payments/v2/custom/models/refund.test.ts`).

## Workflow
[reuse skill: path-team-determination | when: (any path) | provides: team determination logic]

## Verification
- Test with paths like `sdk/tests/payments/v2/custom/models/refund.test.ts` (should return `@example/core`).
- Test with `sdk/src/payments/v1/generated/models/refund.py` (should return `@example/payments`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- Delegates to the path-team-determination skill for accurate team determination.
- Ensures conditions are evaluated in the specified order (a → b → c → d → e → default).
- The default team is only used when none of the conditions are met.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
