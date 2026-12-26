---
name: CO-co10-h06
description: |
  Provisional Skill for Team Assignment with Reuse
---

# Provisional Skill for Team Assignment with Reuse

## Purpose
Determine team ownership based on path components, using a shared check for immediate payments directory.

## When to Use
Use when evaluating file paths in the SDK to determine team ownership, leveraging the shared payment directory check.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
1. [reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: team label @example/payments]
2. If the reused skill returns @example/payments, assign that label.
3. If not, check if the path contains `generated`, `v2`, or `models` (any depth). If yes, assign to `@example/sdk-tooling`.
4. Else, if the path starts with `sdk/tests/`, assign to `@example/quality`.
5. Else, if the filename ends with `.py`, assign to `@example/core`.
6. Default to `@example/payments` if none of the above apply.

## Verification
- Confirm the reuse reference correctly identifies paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- Validate that other conditions (generated, v2, models, .py) are evaluated only when the immediate payments check does not apply.
- Ensure the default assignment to `@example/payments` is only for paths not covered by other conditions.

## Constraints / Guardrails
- Only applies to paths in the SDK context.
- The reuse reference takes precedence over other conditions.
- Default to `@example/payments` only when none of the other conditions are met.

## Output
Team label based on the evaluation steps, prioritizing the immediate payments check first.
