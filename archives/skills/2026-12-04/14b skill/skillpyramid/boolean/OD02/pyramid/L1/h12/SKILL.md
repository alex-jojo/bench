---
name: od-od02-h12
description: |
  **Skill:**
---

If the order is placed via the app (`c`), includes a store-brand item (`e`), and was placed on a weekend (`f`), then **"Free shipping"** is applied.  

# Free Shipping Promotion Check

## Purpose
Determine if the "Free shipping" promotion should be applied based on order placement channel, store-brand item inclusion, and weekend order status.

## When to Use
When evaluating promotion eligibility for orders placed via the app, containing store-brand items, and placed on weekends.

## Inputs / Expected Context
- Order placement channel (app or otherwise)
- Presence of store-brand items in the order
- Order placement day (weekend or weekday)
- Merchandise subtotal (for potential reuse of subtotal checks)

## Workflow
1. [reuse skill: check-subtotal-for-cny20-off | when: evaluating promotions | provides: subtotal threshold check]
2. Verify if the order was placed via the app (`c`), includes a store-brand item (`e`), and was placed on a weekend (`f`).
3. If all three conditions are true, apply the "Free shipping" promotion.
4. If any condition is false, proceed to evaluate other promotion conditions.

## Verification
Confirm that the "Free shipping" promotion is applied only when `c`, `e`, and `f` are all true, and that the reuse reference to the subtotal check is correctly implemented in the workflow.

## Constraints / Guardrails
- Only applies to "Free shipping" promotion
- Excludes other factors like membership status or subtotal amounts
- Does not override higher-priority conditions if they exist
- Subtotal check is referenced but not evaluated for this promotion

## Output
Boolean indicating whether "Free shipping" promotion should be applied based on the app, store-brand item, and weekend placement conditions.
