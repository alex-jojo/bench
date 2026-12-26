---
name: check-subtotal-for-cny20-off
description: |
  Validate merchandise subtotal ≥ CNY 200 for promotion eligibility
---

# Validate Merchandise Subtotal Threshold

## Purpose
Verify if the merchandise subtotal before discounts and excluding shipping meets the CNY 200 threshold for promotion eligibility

## When to Use
When evaluating any promotion condition that requires validation of merchandise subtotal ≥ CNY 200

## Inputs / Expected Context
- Merchandise subtotal amount (before discounts and shipping)
- Promotion evaluation context with access to fact d

## Workflow
1. [reuse skill: check-subtotal-for-cny20-off | when: validating subtotal threshold | provides: boolean result]
2. Use the result from the reused skill to determine promotion eligibility

## Verification
Confirm the subtotal calculation matches the order data and the boolean output aligns with the CNY 200 threshold rule

## Constraints / Guardrails
- Only applies to subtotal validation for promotion eligibility
- Excludes shipping costs and discounts from subtotal calculation
- Does not consider other factors like membership status or order channel

## Output
Boolean indicating whether merchandise subtotal meets the CNY 200 threshold
