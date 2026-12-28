---
name: OD-od01-h20
description: |
  Applies "CNY 20 off" promotion when member status (b) is true, with reuse of double-points-first-order-app for overlapping conditions.
---

# Double Points for First Order via App

## Purpose
Applies "CNY 20 off" promotion when member status is true, while reusing the double-points-first-order-app skill for overlapping conditions.

## When to Use
When the customer is a "Member" (b = true), and the order meets the conditions for "Double points" promotion (a = true and c = true).

## Inputs / Expected Context
- b: Member status (true/false)
- a: First order (true/false)
- c: Order placed via app (true/false)

## Workflow
1. Check if the customer is a "Member" (b = true). If true, apply "CNY 20 off" promotion.
2. [reuse skill: double-points-first-order-app | when: a and c | provides: double points promotion]
3. If the double-points-first-order-app conditions are met, apply "Double points" promotion instead of "CNY 20 off".
4. If neither condition is met, evaluate next conditions (d and e) or default to "No promotion".

## Verification
Confirm the promotion by checking member status (b), first order status (a), and app usage (c) in the order details.

## Constraints / Guardrails
- "CNY 20 off" takes precedence over "Double points" when both conditions are met.
- The double-points-first-order-app skill is only used when a and c are true.
- Assumes the order context includes the a, b, c facts.

## Output
"CNY 20 off" promotion applied when member status is true, or "Double points" when a and c are true.
