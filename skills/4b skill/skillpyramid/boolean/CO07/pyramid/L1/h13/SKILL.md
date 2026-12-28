---
name: CO-co07-h13
description: |
  Determines the team for a file path by delegating to the path-team-determination skill when the path contains a 'generated' directory component.
---

# Path Team Determination for Generated Files

## Purpose
Delegates team determination to the path-team-determination skill when the file path contains a 'generated' directory component.

## When to Use
- When evaluating team assignments for files with 'generated' in their path.
- When the path structure requires adherence to the standardized condition evaluation order.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/orders/v2/generated/models/dispatch.ts`).

## Workflow
[reuse skill: path-team-determination | when: contains 'generated' directory | provides: team determination via condition evaluation]

## Verification
- Test with paths like `sdk/src/payments/v1/generated/models/refund.py` (should return `@example/payments`).
- Test with `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` (should return `@example/core`).

## Constraints / Guardrails
- Delegation occurs only when the path contains a 'generated' directory component.
- The standardized condition evaluation order (a → b → c → d → e → default) is preserved.
- File extensions do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
