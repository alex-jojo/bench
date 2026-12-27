---
name: OD-od05-h11
description: |
  Applies "Double points" promotion if the order was placed through the app (c is true), with a reuse check for weekend free shipping.
---

# OD-od05-h11: Double Points on App Orders

## Purpose
Applies "Double points" promotion when the order is placed via the app, with a check for weekend free shipping.

## When to Use
When the customer placed the order through the app (c = true).

## Inputs / Expected Context
- c: Order placed via the app (true/false)
- f: Order placed on Saturday/Sunday (true/false)

## Workflow
1. Check if the order was placed via the app (c = true).
2. If true, apply "Double points" promotion.
3. [reuse skill: free-shipping-on-weekend | when: f = true | provides: "Free shipping" promotion]
4. If the order is on a weekend (f = true), apply "Free shipping" promotion in addition to "Double points" (if applicable).

## Verification
Confirm the order was placed via the app (c = true) and check if the order day is a weekend (f = true) to ensure both promotions are applied correctly.

## Constraints / Guardrails
- Only applies "Double points" if the order was placed via the app (c = true).
- "Free shipping" is applied only if the order is on a weekend (f = true) and is a separate promotion.
- No conflict between promotions if both conditions are met.

## Output
"Double points" promotion applied if the order was placed via the app (c = true). If the order is on a weekend (f = true), "Free shipping" is also applied.
