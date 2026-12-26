---
name: od-od02-h17
description: |
  Check if order includes store-brand item (fact e) to apply "Free shipping" promotion, reusing subtotal check for CNY 20 off
---

# Check Store-Brand Item for Free Shipping

## Purpose
Verify if the order includes a store-brand item (fact e) to trigger the "Free shipping" promotion, while reusing the shared subtotal validation for CNY 200 threshold checks

## When to Use
When evaluating promotion eligibility for "Free shipping" based on store-brand item presence (fact e), and when needing to check CNY 200 subtotal threshold for other promotions

## Inputs / Expected Context
- Order details including merchandise items
- Access to fact e (store-brand item presence)
- Access to fact d (merchandise subtotal before discounts and shipping)

## Workflow
1. [reuse skill: check-subtotal-for-cny20-off | when: evaluating CNY 20 off eligibility | provides: subtotal threshold check]
2. Check if the order includes a store-brand item (fact e)
3. If e is true, apply "Free shipping" promotion
4. If e is false, proceed to evaluate other conditions (not shown in this context)

## Verification
- Confirm presence of store-brand item matches order data
- Verify "Free shipping" is applied when e is true
- Ensure reuse of check-subtotal-for-cny20-off skill for CNY 20 off eligibility when needed

## Constraints / Guardrails
- Only applies to "Free shipping" promotion when e is true
- Subtotal check for CNY 20 off is reused but not directly relevant to this promotion's condition
- Does not consider other factors like membership status or order channel for this specific promotion

## Output
Boolean indicating whether "Free shipping" promotion should be applied based on store-brand item presence
