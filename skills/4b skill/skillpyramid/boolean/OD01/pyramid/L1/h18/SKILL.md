---
name: OD-od01-h18
description: |
  Applies promotions based on order day, store-brand item, and subtotal conditions.
---

# Order Promotion Logic

## Purpose
Applies promotions based on order day, store-brand item, and subtotal conditions.

## When to Use
When evaluating order promotions, prioritize the "Double points" promotion for first orders via app, then apply "Free shipping" for Saturday orders, followed by "CNY 20 off" for store-brand items with a subtotal ≥ CNY 200, and default to "No promotion".

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)
- d: Subtotal ≥ CNY 200 (true/false)
- e: Store-brand item (true/false)
- f: Order placed on Saturday (true/false)

## Workflow
1. [reuse skill: double-points-first-order-app | when: a AND c | provides: Double points]  
   Check if the order is a first order (a) and placed via app (c). If true, apply "Double points".
2. If not, check if the order was placed on Saturday (f). If true, apply "Free shipping".
3. If not, check if the order includes a store-brand item (e) and has a subtotal ≥ CNY 200 (d). If true, apply "CNY 20 off".
4. If not, check if the order includes a store-brand item (e). If true, apply "Double points".
5. Default: Apply "No promotion".

## Verification
Confirm the promotion by checking the order's a, c, d, e, and f facts in the order details.

## Constraints / Guardrails
- Only applies "Double points" when a and c are true.
- "Free shipping" takes precedence over other promotions if applicable.
- "CNY 20 off" and "Double points" are applied only if their conditions are met.
- Assumes the order context includes the a, c, d, e, and f facts.

## Output
"Double points", "Free shipping", "CNY 20 off", or "No promotion" applied based on order conditions.
