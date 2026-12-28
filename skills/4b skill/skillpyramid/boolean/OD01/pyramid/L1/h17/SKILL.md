---
name: OD-od01-h17
description: |
  Applies "CNY 20 off" promotion when merchandise subtotal is ≥ CNY 200 (d), checked first. If not met, delegates to other conditions, including double points promotion for first-order app users.
---

# CNY 20 Off for Subtotal ≥ CNY 200

## Purpose
Provides "CNY 20 off" promotion when the order's merchandise subtotal meets the threshold, checked first before other promotions.

## When to Use
When the merchandise subtotal is ≥ CNY 200 (d), apply "CNY 20 off". If not, check other conditions, including double points promotion for first-order app users.

## Inputs / Expected Context
- d: Merchandise subtotal ≥ CNY 200 (true/false)
- a: First order (true/false)
- c: Order placed via app (true/false)
- b: Membership status (true/false)
- e: Store-brand item (true/false)
- f: Weekend order (true/false)

## Workflow
1. Check if d is true. If yes, apply "CNY 20 off".
2. Else, check if [reuse skill: double-points-first-order-app | when: a AND c | provides: Double points]. If true, apply "Double points".
3. Else, check other conditions (b, e, f) in order.
4. If none are true, apply default promotion ("No promotion").

## Verification
Confirm the promotion by checking the subtotal (d) first, then the double points conditions (a AND c) if applicable.

## Constraints / Guardrails
- Only applies "CNY 20 off" when d is true.
- Delegates to double points promotion when a AND c are true.
- Assumes the order context includes all relevant facts (a, b, c, d, e, f).

## Output
"CNY 20 off" if d is true; "Double points" if a AND c are true and d is false; otherwise, default promotion.
