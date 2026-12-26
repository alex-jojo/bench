---
name: OD-od11-h09
description: |
  Apply "Free shipping" when order is placed via app (c) and subtotal ≥CNY 200 (d), prioritizing this condition in evaluation order
---

# Free Shipping Promotion Condition

## Purpose
Trigger "Free shipping" promotion when the order is placed via the app (c) and merchandise subtotal is ≥CNY 200 (d), ensuring this condition is evaluated before others.

## When to Use
When the customer placed the order through the app (c) and the merchandise subtotal before discounts is at least CNY 200 (d), regardless of other facts like membership status or weekend order.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)
- Predefined condition order: [e, c AND d, e AND f]

## Workflow
[reuse skill: promotion-condition-evaluation | when: c AND d | provides: Free shipping]
1. Defer to promotion-condition-evaluation to evaluate conditions in fixed order
2. If condition (c AND d) is true, apply "Free shipping" promotion
3. If condition is false, allow subsequent conditions to take precedence

## Verification
Confirm "Free shipping" is applied when c (app) and d (subtotal ≥200) are both true, even if other conditions (e.g., e AND f) would also be true.

## Constraints / Guardrails
- This skill only defines the trigger (c AND d) and associated promotion label
- Evaluation order is managed by promotion-condition-evaluation
- No promotion logic is embedded in this skill itself

## Output
"Free shipping" promotion label when condition (c AND d) is true
