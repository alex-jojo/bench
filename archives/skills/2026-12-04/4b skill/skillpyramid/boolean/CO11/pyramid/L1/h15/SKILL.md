---
name: CO-co11-h15
description: |
  Determines team ownership based on directory structure, prioritizing `payments` immediately after `sdk/src/` or `sdk/tests/` as per the RELATION ANALYZER's validated rules.
---

# CO-co11-h15: Payments Module Identifier

## Purpose
Identify team ownership for files in the `sdk/src/payments/` or `sdk/tests/payments/` directory structure, prioritizing the `payments` directory over deeper components like `v2` or `generated`.

## When to Use
- Paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- Directories immediately after `sdk/src/` or `sdk/tests/` are exactly `payments`

## Inputs / Expected Context
- File path relative to `sdk/src/` or `sdk/tests/`
- Directory structure containing `payments` as the immediate child of `sdk/src/` or `sdk/tests/`

## Workflow
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.
2. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, delegate to [reuse skill: payments-module-identifier | when: payments directory | provides: team ownership].
3. Ignore deeper directories like `v2`, `generated`, or `models` in this context.

## Verification
- Confirm the directory structure matches `sdk/src/payments/` or `sdk/tests/payments/`.
- Ensure the `payments` directory is the immediate child of `sdk/src/` or `sdk/tests/`.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/payments` when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
