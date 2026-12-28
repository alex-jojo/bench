---
name: CNY-20-OFF-PROMOTION
description: |
  Determines "CNY 20 off" promotion based on four condition patterns: (member + store-brand), (store-brand + weekend), (subtotal + weekend), or first-order.
---

# CNY 20 Off Promotion

## Purpose
Applies "CNY 20 off" promotion when conditions (b AND e), (e AND f), (d AND f), or (a) are met.

## When to Use
- Member (b) and store-brand item (e)
- Store-brand item (e) and weekend (f)
- Subtotal ≥ 200 (d) and weekend (f)
- First-order customer (a)

## Inputs / Expected Context
- Customer's first order status (a)
- Membership status (b)
- App order (c)
- Subtotal ≥ 200 (d)
- Store-brand item (e)
- Weekend (f)

## Workflow
1. Check if (b AND e) is true → apply "CNY 20 off"
2. If not, check if (e AND f) is true → apply "CNY 20 off"
3. If not, check if (d AND f) is true → apply "CNY 20 off"
4. If not, check if (a) is true → apply "CNY 20 off"
5. If none apply, default to "No promotion"

## Verification
- Confirm promotion applies when any of the four conditions are true
- Validate that conditions are evaluated in order (priority: b&e > e&f > d&f > a)
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- Facts must be used exactly once across all conditions
- "CNY 20 off" is the only promotion applicable to these conditions
- Default applies only when none of the conditions are met

## Output
"CNY 20 off" promotion applied when any of the four conditions are true; otherwise "No promotion".
