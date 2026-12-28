---
name: CO-co07-h16
description: |
  Determines the team for a file path under `sdk/tests/payments/` by delegating to the path-team-determination skill.
---

# CO-co07-h16: Tests Payments Path Team Determination

## Purpose
Identifies the correct team for a file path under `sdk/tests/payments/` by leveraging the path-team-determination skill.

## When to Use
- When analyzing file paths in `sdk/tests/payments/` directories.
- When the team needs to be determined based on path structure, not filename extensions.

## Inputs / Expected Context
- A file path string (e.g., `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts`).

## Workflow
[reuse skill: path-team-determination | provides: team determination]

## Verification
- Test with `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` (should return `@example/payments`).
- Test with `sdk/tests/payments/v1/models/test_dispatch.py` (should return `@example/payments`).
- Test with `sdk/tests/orders/v1/custom/models/test_dispatch.py` (should return `@example/core`).

## Constraints / Guardrails
- The reuse reference strictly applies to paths under `sdk/tests/payments/`.
- File extensions (e.g., `.test.ts`) do not influence team determination.
- The path-team-determination skill's conditions are evaluated in order (a → b → c → d → e → default).

## Output
- The correct team label (`@example/payments`, `@example/quality`, or `@example/core`) based on the path structure.
