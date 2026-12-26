---
name: OD-od11-h12
description: |
  **Skill for Instance H12:**
---

# Evaluate Promotion Eligibility for Instance H12

## Purpose
Determine the applicable promotion for an order with specific customer and order attributes

## When to Use
When processing an order with: 
- No prior orders (a = false)
- Member status (b = true)
- Website placement (c = false)
- Subtotal < CNY 200 (d = false)
- Third-party brands (e = false)
- Weekend order (f = true)

## Inputs / Expected Context
- Customer order data including: 
  - Prior order status (a)
  - Membership status (b)
  - Order channel (c)
  - Merchandise subtotal (d)
  - Brand type (e)
  - Order day (f)

## Workflow
1. Check if condition 1 applies: (a AND b) → First order and member status
2. Check if condition 2 applies: (c AND [reuse skill: check-merchandise-subtotal-for-cny20-off | when: check subtotal ≥ CNY 200 | provides: boolean result]) → App placement and subtotal ≥ CNY 200
3. Check if condition 3 applies: (e AND f) → Store-brand and weekend order
4. If all conditions false, apply default "No promotion"

## Verification
Confirm all three conditions are evaluated in sequence and default is applied when necessary

## Constraints / Guardrails
- Requires explicit evaluation of all three conditions in order
- Must use [reuse skill: check-merchandise-subtotal-for-cny20-off] for subtotal validation
- Default applies only when all conditions fail

## Output
Applicable promotion label ("No promotion" in this case)
