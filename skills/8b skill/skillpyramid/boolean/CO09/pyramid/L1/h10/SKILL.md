---
name: CO-co09-h10
description: |
  Assigns paths with 'generated' or 'models' directories to @example/sdk-tooling after verifying payments directory ownership
---

# Path Ownership with Generated/Models Check

## Purpose
Assigns file paths containing 'generated' or 'models' directories to @example/sdk-tooling, after first verifying payments directory ownership via a dedicated check.

## When to Use
- Paths with 'generated' or 'models' directories
- When payments directory ownership needs explicit verification

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. [reuse skill: payments-directory-check | when: payments directory check | provides: payments ownership verification]
2. If payments-directory-check returns @example/payments, use that team
3. Else, check if path contains 'generated' or 'models' directories
4. If found, assign to @example/sdk-tooling
5. Else, apply default team logic

## Verification
- Confirm paths like `sdk/src/payments/v2/models/refund.py` return @example/payments
- Ensure paths like `sdk/src/orders/v1/generated/models/dispatch.py` return @example/sdk-tooling

## Constraints / Guardrails
- Payments directory check must be evaluated first (condition a)
- 'generated' and 'models' checks only occur if payments directory is not present
- Does not handle paths with 'v2' directories or other patterns

## Output
- @example/payments if payments directory is present
- @example/sdk-tooling if 'generated' or 'models' directories are found
