---
name: co-co09-h19
description: |
  Determines team ownership based on path conditions, prioritizing payments directory checks
---

# Path Team Ownership Check

## Purpose
Identifies team ownership by evaluating path conditions with priority given to payments directories.

## When to Use
- Paths requiring team ownership determination
- When path analysis is needed before other conditions

## Inputs / Expected Context
- File path string to analyze

## Workflow
1. [reuse skill: payments-directory-check | when: path contains payments directory | provides: payments team check]
2. If payments team is confirmed, return @example/payments
3. Else, check for presence of v2 (d), models (e), or generated (c) directories
4. If any of these directories are found, return @example/core
5. If none, proceed to evaluate other conditions

## Verification
- Confirm paths like `sdk/src/payments/v2/models/refund.py` return @example/payments
- Ensure paths like `sdk/src/orders/v2/custom/models/dispatch.py` return @example/core
- Validate paths without payments directories or special directories return default team

## Constraints / Guardrails
- Payments directory check must be evaluated first (condition a)
- Does not consider deeper directories when payments directory is present
- Maintains original logic for non-payments paths

## Output
- @example/payments if payments directory is present
- @example/core if v2, models, or generated directories are found
- Default team for other paths
