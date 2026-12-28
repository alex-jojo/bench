---
name: OD-od01-h01
description: |
  Applies double points promotion based on membership and app usage for first orders.
---

# Double Points for First Order via App

## Purpose
Provides double points promotion when a customer places their first order through the app and is a member.

## When to Use
When the customer is a member (b = true), the order is via app (c = true), and the order is a first order (a = true).

## Inputs / Expected Context
- a: First order (true/false)
- b: Membership status (true/false)
- c: Order placed via app (true/false)

## Workflow
1. Check if the order is a first order (a) and placed via app (c).
2. If both conditions are true, delegate to [reuse skill: double-points-first-order-app | when: a and c | provides: Double points].
3. If either condition is false, evaluate other promotion rules.

## Verification
Confirm the promotion by checking the first order status (a), membership (b), and app usage (c) in the order details.

## Constraints / Guardrails
- Only applies when a, b, and c are true.
- Does not override other promotion rules if they are also applicable.
- Assumes the order context includes the a, b, and c facts.

## Output
"Double points" promotion applied when a first order is placed via app and the customer is a member.
