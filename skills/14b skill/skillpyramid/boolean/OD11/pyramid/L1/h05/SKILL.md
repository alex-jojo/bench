---
name: OD-od11-h05
description: |
  **Skill Induction for Instance H05** with shared subtotal validation
---

# Skill Induction for Instance H05

## Purpose
Determine promotion eligibility for "CNY 20 off" by evaluating merchandise subtotal (via shared check) and order day conditions

## When to Use
When evaluating promotion conditions for orders where merchandise subtotal (d) and order day (f) are relevant factors

## Inputs / Expected Context
- Merchandise subtotal value (d)
- Order day (f)
- Promotion conditions hierarchy

## Workflow
1. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: evaluating "CNY 20 off" promotion | provides: subtotal ≥ CNY 200 check]
2. If subtotal meets threshold (d: true), apply "CNY 20 off" promotion
3. If subtotal does not meet threshold, check if order was placed on weekend (f: true)
4. Return "CNY 20 off" promotion label if either condition is satisfied

## Verification
Confirm the reuse reference correctly implements the CNY 200 threshold check and that weekend condition is evaluated as fallback

## Constraints / Guardrails
- Must prioritize subtotal check before weekend evaluation
- Does not consider membership status or app channel factors
- Only applies to "CNY 20 off" promotion

## Output
"CNY 20 off" promotion label if conditions are met, otherwise proceed to next promotion check
