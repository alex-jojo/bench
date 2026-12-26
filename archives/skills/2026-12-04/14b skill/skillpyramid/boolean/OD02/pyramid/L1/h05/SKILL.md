---
name: OD-od02-h05
description: |
  **Skill:** Apply "CNY 20 off" promotion based on validated subtotal threshold
---

# Apply CNY 20 Off Promotion

## Purpose
Trigger the "CNY 20 off" promotion when the merchandise subtotal (before discounts and shipping) meets the CNY 200 threshold, using a shared validation operation

## When to Use
When evaluating promotion eligibility for orders where fact `d` (subtotal ≥ CNY 200) is true

## Inputs / Expected Context
- Merchandise subtotal amount (before discounts and shipping)
- Promotion evaluation context with access to fact `d`

## Workflow
1. [reuse skill: check-subtotal-for-cny20-off | when: fact `d` is true | provides: "CNY 20 off" promotion eligibility]
2. If the subtotal meets the threshold, apply "CNY 20 off" promotion
3. If the subtotal does not meet the threshold, continue evaluating other promotion conditions

## Verification
Confirm the reuse reference correctly delegates to check-subtotal-for-cny20-off and that the "CNY 20 off" promotion is applied when fact `d` is true

## Constraints / Guardrails
- Only applies to "CNY 20 off" promotion
- Excludes shipping costs and discounts from subtotal calculation
- Does not consider other factors like membership status or order channel

## Output
Boolean indicating whether "CNY 20 off" promotion should be applied based on subtotal threshold
