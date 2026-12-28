---
name: double-points-first-order-app
description: |
  Applies double points promotion when a first order is placed via the app.
---

# Double Points for First Order via App

## Purpose
Provides double points promotion when a customer places their first order through the app.

## When to Use
When the customer's order is their first (a = true) and the order was placed through the app (c = true).

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)

## Workflow
1. Check if the order is a first order (a) and placed via the app (c).
2. If both conditions are true, apply "Double points" promotion.
3. If either condition is false, delegate to other promotion rules.

## Verification
Confirm the promotion by checking the first order status (a) and app usage (c) in the order details.

## Constraints / Guardrails
- Only applies when both a and c are true.
- Does not override other promotion rules if they are also applicable.
- Assumes the order context includes the a and c facts.

## Output
"Double points" promotion applied when a first order is placed via the app.
