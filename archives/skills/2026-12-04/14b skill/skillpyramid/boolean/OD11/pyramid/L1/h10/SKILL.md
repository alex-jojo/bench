---
name: OD-od11-h10
description: |
  Evaluate promotion eligibility for first-time non-member website orders
---

# Evaluate Promotion Eligibility for Website Orders

## Purpose
Determine the correct promotion label for first-time non-member website orders with store-brand items placed on weekends

## When to Use
When processing orders where:
- a = true (first order)
- b = false (non-member)
- c = false (website channel)
- e = true (store-brand item)
- f = true (weekend placement)

## Inputs / Expected Context
- Order facts (a, b, c, d, e, f)
- [reuse skill: check-merchandise-subtotal-for-cny20-off | when: check subtotal | provides: d ≥ CNY 200?]

## Workflow
1. Confirm order is first-time (a = true)
2. Verify non-member status (b = false)
3. Check order channel is website (c = false)
4. Validate store-brand item presence (e = true)
5. Confirm weekend placement (f = true)
6. Evaluate conditions in order:
   a. If (b AND c) → CNY 20 off (not applicable here)
   b. If (a AND [reuse skill: check-merchandise-subtotal-for-cny20-off | when: check subtotal | provides: d ≥ CNY 200?]) → CNY 20 off (not applicable here)
   c. If (e AND f) → Free shipping (not applicable here)
7. Apply default "No promotion" when all conditions fail

## Verification
Ensure all three conditions are explicitly false and default is applied correctly despite presence of e = true and f = true

## Constraints / Guardrails
- Must follow strict condition evaluation order
- Cannot override default with partial condition matches
- Subtotal check delegated to shared skill
- Website channel (c = false) prevents promotion eligibility

## Output
"No promotion" label for this specific order configuration
