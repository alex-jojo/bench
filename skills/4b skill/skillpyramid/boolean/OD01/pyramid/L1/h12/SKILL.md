---
name: OD-od01-h12
description: |
  Applies free shipping promotion when the order is placed through the app (fact c). Checks conditions in order, with reuse of the double-points-first-order-app skill for overlapping scenarios.
---

# Free Shipping for App Orders

## Purpose
Provides free shipping promotion when an order is placed through the app. Checks conditions in order, with reuse of the double-points-first-order-app skill for overlapping scenarios.

## When to Use
When the order is placed through the app (c = true), or when the customer's first order (a = true) and app usage (c = true) apply to the double-points-first-order-app skill.

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)
- d: Subtotal >= CNY 200 (true/false)
- f: Order on Saturday/Sunday (true/false)

## Workflow
1. Check if the customer's first order (a) and app usage (c) are true. If so, apply "Double points" promotion via [reuse skill: double-points-first-order-app | when: a and c | provides: double points].
2. If the above condition is false, check if the order is placed through the app (c). If true, apply "Free shipping".
3. If the above condition is false, check if the subtotal is at least CNY 200 (d). If true, apply "CNY 20 off".
4. If the above condition is false, check if the order is on Saturday or Sunday (f). If true, apply "Double points".
5. If none of the above apply, apply "No promotion".

## Verification
Confirm the promotion by checking the order's context for app usage (c), first order status (a), subtotal (d), and day (f). Ensure the double-points-first-order-app skill is correctly referenced for overlapping scenarios.

## Constraints / Guardrails
- Only applies when the order is placed through the app (c) or when a and c are true for the double-points-first-order-app skill.
- Ensures conditions are checked in order, with the double-points-first-order-app skill taking precedence for overlapping scenarios.
- Assumes the order context includes the a, c, d, and f facts.

## Output
"Free shipping" promotion applied when the order is placed through the app (c), or "Double points" when a and c are true via the double-points-first-order-app skill.
