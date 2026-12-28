---
name: CO-co07-h05
description: |
  Determines the team for a file path by evaluating conditions in a specific order and delegating to the path-team-determination skill.
---

# Path Team Determination for Generated Directories

## Purpose
Identifies the correct team for a file path by evaluating conditions in a specific order, leveraging the path-team-determination skill for accurate team assignment.

## When to Use
- When determining the team for a file path that includes a `generated` directory component.
- When the path structure needs to be analyzed against predefined conditions for team assignment.

## Inputs / Expected Context
- A file path string (e.g., `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts`).

## Workflow
[reuse skill: path-team-determination | when: directory structure meets path conditions | provides: team assignment based on path conditions]

## Verification
- Test with paths like `sdk/src/payments/v1/generated/models/refund.py` (should return `@example/payments`).
- Test with `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` (should return `@example/core` based on path-team-determination logic).

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c → d → e → default).
- The default team is only used when none of the conditions are met.
- File extensions (e.g., `.py`, `.ts`) do not influence team determination.

## Output
- The correct team label (`@example/payments`, `@example/quality`, `@example/core`) based on the path structure.
