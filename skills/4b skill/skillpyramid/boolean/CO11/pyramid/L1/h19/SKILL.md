---
name: CO-co11-h19
description: |
  Determines the team for files in `sdk/src/` when no specific conditions are met, using the `payments-module-identifier` skill to prioritize `payments` directory ownership.
---

# CO-co11-h19

## Purpose
Identify the team for files in `sdk/src/` when no specific conditions are met, using the `payments-module-identifier` skill to prioritize `payments` directory ownership.

## When to Use
- Paths in `sdk/src/` without `payments`, `generated`, `v2`, or `models` directories.
- Files not ending with `.py` or in test directories.

## Inputs / Expected Context
- File path relative to `sdk/src/`.
- Absence of `payments`, `generated`, `v2`, or `models` directories.
- Filename not ending with `.py`.

## Workflow
1. [reuse skill: payments-module-identifier | when: path starts with `sdk/src/payments/` | provides: team ownership check].
2. If the path does not meet `payments` directory conditions, apply default label `@example/sdk-tooling`.

## Verification
- Confirm the path does not start with `sdk/src/payments/` or contain `payments` as an immediate child directory.
- Ensure the default label is applied when no conditions are met.

## Constraints / Guardrails
- Only applies to paths in `sdk/src/` without `payments` directory.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/sdk-tooling` when no specific conditions (a, b, c, d, e) are met.
