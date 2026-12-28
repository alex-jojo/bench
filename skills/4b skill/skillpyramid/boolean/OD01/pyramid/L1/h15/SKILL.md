---
name: OD-od01-h15
description: |
  Determines promotion based on membership (b) and order day (f), with integration of shared "Double points" condition for first order (a) and app usage (c).
---

# Double Points for First Order via App

## Purpose
Provides double points promotion when a customer places their first order through the app, or determines promotion based on membership (b) and order day (f).

## When to Use
When the customer is a member (b), the order is placed on Saturday (f), or the conditions for the shared "Double points" promotion (a and c) are met.

## Inputs / Expected Context
- a: First order (true/false)
- b: Member status (true/false)
- c: Order placed via app (true/false)
- f: Order day (Saturday/Sunday)

## Workflow
1. [reuse skill: double-points-first-order-app | when: a and c | provides: Double points promotion]
2. If the above reuse is not applicable, check if the customer is a member (b) and the order is on Saturday (f). If both are true, apply "CNY 20 off".
3. If the above condition is false, check if the order is on Saturday (f). If true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Verification
Confirm the promotion by checking the first order status (a), membership (b), app usage (c), and order day (f) in the order details.

## Constraints / Guardrails
- The shared "Double points" promotion (a and c) takes precedence over other conditions.
- Only applies when the shared condition is met or the membership/weekend conditions are valid.
- Assumes the order context includes the a, b, c, and f facts.

## Output
"Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the first applicable condition.
