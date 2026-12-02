---
name: CO-co11-h04
description: |
  Determines team ownership for files in the `sdk/src/payments/` directory structure by delegating to a dedicated module identifier skill.
---

# CO-co11-h04: Payments Directory Identifier

## Purpose
Identifies team ownership for files in the `sdk/src/payments/` directory structure by delegating to a dedicated module identifier skill.

## When to Use
- Paths starting with `sdk/src/payments/`
- Directories immediately after `sdk/src/` are exactly `payments`

## Inputs / Expected Context
- File path relative to `sdk/src/`
- Directory structure containing `payments` as the immediate child of `sdk/src/`

## Workflow
1. Check if the path starts with `sdk/src/payments/`.
2. [reuse skill: payments-module-identifier | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: determines team as @example/payments]
3. The skill automatically handles deeper directory structures (e.g., `v2`, `codecs`) without overriding the `payments` directory check.

## Verification
- Confirm the directory structure matches `sdk/src/payments/`.
- Ensure the reuse reference correctly delegates to `payments-module-identifier`.

## Constraints / Guardrails
- Only applies to paths starting with `sdk/src/payments/`.
- Does not override other conditions if `payments` is not the immediate child directory.

## Output
`@example/payments` when the path starts with `sdk/src/payments/`
