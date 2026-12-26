---
name: co-co09-h15
description: |
  Determines team ownership by prioritizing payments directory checks (condition a) over other conditions, then evaluating models directory (condition e) as a secondary check
---

# Path Team Ownership Check

## Purpose
Identifies team ownership by prioritizing payments directory checks (condition a) over other conditions, then evaluating models directory (condition e) as a secondary check.

## When to Use
- Paths requiring team ownership determination with priority to payments directory
- Paths containing models directories when payments directory check fails

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. [reuse skill: payments-directory-check | when: path contains payments directory | provides: payments team ownership]
2. If result is `@example/payments`, return that team
3. If path contains a directory named `models` (fact e):
   - Return `@example/sdk-tooling`
4. If no other conditions are met, default to `@example/core` (filename ends with `.py`)

## Verification
- Confirm paths like `sdk/src/payments/v2/models/refund.py` return `@example/payments`
- Ensure paths like `sdk/src/orders/v1/custom/models/dispatch.py` return `@example/sdk-tooling`
- Validate default behavior for paths like `sdk/src/utils/helper.py` returns `@example/core`

## Constraints / Guardrails
- Payments directory check must be evaluated first via the shared skill
- Models directory check (condition e) is only used when condition a is not met
- Does not consider deeper directories like `v2`, `generated`, or `models` when condition a is satisfied

## Output
- `@example/payments` if path matches condition a
- `@example/sdk-tooling` if models directory is present and condition a is not met
- `@example/core` as default for .py files when no other conditions apply
