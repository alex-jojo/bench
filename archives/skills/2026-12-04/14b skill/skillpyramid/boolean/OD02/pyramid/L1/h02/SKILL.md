---
name: od-od02-h02
description: |
  Apply "Free shipping" promotion for Member app orders, delegating subtotal checks to shared skill
---

# Apply Free Shipping for Member App Orders

## Purpose
Determine if "Free shipping" promotion should be applied based on membership and order channel, delegating subtotal validation to shared skill

## When to Use
When evaluating promotion eligibility for orders placed by Members via the app

## Inputs / Expected Context
- Customer membership status (fact b)
- Order placement channel (fact c)
- Access to shared skill for subtotal validation

## Workflow
1. Check if customer is a Member (fact b) and order was placed via the app (fact c)
2. If both true, apply "Free shipping" promotion
3. [reuse skill: check-subtotal-for-cny20-off | when: validating merchandise subtotal threshold | provides: subtotal ≥ CNY 200 verification]
4. Defer to shared skill for subtotal validation if other promotion conditions require it in evaluation context

## Verification
Confirm membership status and order channel match, and ensure no conflicting promotions override "Free shipping" based on evaluation context. Verify subtotal validation delegation aligns with shared skill's CNY 200 threshold logic.

## Constraints / Guardrails
- Only applies when b and c are both true
- Delegates to shared skill for subtotal validation but does not directly use its output
- Does not consider other factors like order day or store-brand items

## Output
"Free shipping" promotion applied if conditions are met, with delegation to shared skill for subtotal validation
