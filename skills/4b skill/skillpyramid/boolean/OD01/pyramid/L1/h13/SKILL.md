---
name: OD-od01-h13
description: |
  Applies "CNY 20 off" promotion when merchandise subtotal meets threshold, with reuse of double points promotion logic for first-order app users.
---

# CNY 20 Off for High Subtotal Orders

## Purpose
Applies "CNY 20 off" promotion when merchandise subtotal meets threshold, with integration of double points promotion logic for first-order app users.

## When to Use
When the merchandise subtotal is ≥ CNY 200 (fact **d**) and the order is a first order (a) placed via the app (c).

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)
- d: Merchandise subtotal ≥ CNY 200 (true/false)

## Workflow
1. Check if the customer is a first order (a) and placed via the app (c).  
   [reuse skill: double-points-first-order-app | when: a AND c | provides: Double points promotion]
2. If the above condition is true, apply "Double points" promotion instead of "CNY 20 off".
3. If the above condition is false, check if the merchandise subtotal is ≥ CNY 200 (fact **d**).
4. If **d** is true, apply "CNY 20 off" promotion.
5. If none of the above conditions are met, apply "No promotion".

## Verification
Confirm the promotion by checking the first order status (a), app usage (c), and subtotal (d) in the order details.

## Constraints / Guardrails
- Only applies "CNY 20 off" when **d** is true and the double points conditions (a AND c) are false.
- Ensures "Double points" promotion takes precedence when applicable.
- Assumes the order context includes the a, c, and d facts.

## Output
"CNY 20 off" promotion applied when merchandise subtotal meets threshold, with integration of double points promotion logic for first-order app users.
