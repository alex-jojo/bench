---
name: free-shipping-on-weekend
description: |
  Applies "Free shipping" promotion when order is placed on Saturday or Sunday.
---

# Free Shipping on Weekend

## Purpose
Provides "Free shipping" promotion for orders placed on weekends.

## When to Use
When the order is placed on Saturday (f = true) or Sunday (f = true).

## Inputs / Expected Context
- f: Order placed on Saturday or Sunday (true/false)

## Workflow
1. Check if the order day is Saturday or Sunday (f = true).
2. If true, apply "Free shipping" promotion.
3. If false, proceed to other conditions.

## Verification
Confirm the order day is Saturday or Sunday (f = true) to ensure "Free shipping" is applied.

## Constraints / Guardrails
- Only applies to weekend orders; does not conflict with other promotions.
- Assumes f is correctly evaluated as true for weekends.

## Output
"Free shipping" promotion applied when order is placed on Saturday or Sunday.
