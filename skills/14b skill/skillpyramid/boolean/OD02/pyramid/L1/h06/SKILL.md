---
name: od-od02-h06
description: |
  Provisional Skill for Instance H06 with reused subtotal check
---

# Provisional Skill for Instance H06

## Purpose
Apply "Double points" promotion when customer is first-time order (a) and member (b), regardless of other factors

## When to Use
When evaluating promotion eligibility for orders with first-time customers who are members (a AND b)

## Inputs / Expected Context
- Customer has no prior completed orders (a)
- Customer is a member (b)
- Order placement day (f)
- Order channel (c)
- Merchandise subtotal (d)
- Product brand status (e)
- [reuse skill: check-subtotal-for-cny20-off | when: evaluating promotion eligibility | provides: verifies CNY 200 subtotal threshold]

## Workflow
1. Confirm customer has no prior orders (a) and is a member (b)
2. If both conditions are true, apply "Double points" promotion
3. If conditions are not met, evaluate other promotion rules using additional factors (d, e, f, c)
4. For scenarios requiring subtotal validation, use check-subtotal-for-cny20-off to verify CNY 200 threshold

## Verification
Confirm "Double points" is applied when a and b are true, and verify other promotion rules are evaluated correctly when a and/or b are false

## Constraints / Guardrails
- Only applies "Double points" when a and b are both true
- Does not consider order day (f), channel (c), subtotal (d), or product brands (e) for this specific promotion
- Uses check-subtotal-for-cny20-off for other promotion conditions requiring subtotal validation

## Output
Promotion label "Double points" when a and b are true, or other applicable promotion labels based on additional conditions
