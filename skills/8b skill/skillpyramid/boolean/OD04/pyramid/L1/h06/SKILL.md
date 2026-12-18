---
name: od-od04-h06
description: |
  Applies "Double points" promotion when a customer has no prior orders (a = true) and the order includes a store-brand item (e = true). Delegates subtotal threshold evaluation to check-subtotal-threshold.
---

# Store Brand and First-Time Order Promotion

## Purpose
Applies "Double points" promotion when a customer has no prior orders (a = true) and the order includes a store-brand item (e = true). Delegates subtotal threshold evaluation to check-subtotal-threshold.

## When to Use
When evaluating promotions for orders meeting first-time customer (a) and store-brand item (e) conditions.

## Inputs / Expected Context
- Customer order history (a)
- Order items (e)
- Merchandise subtotal (for delegated evaluation)

## Workflow
1. [reuse skill: check-subtotal-threshold | when: evaluating subtotal threshold | provides: CNY 200 verification]
2. If subtotal ≥ CNY 200, apply "Double points" promotion.
3. Else, check if a = true (first-time order) and e = true (store-brand item).
4. If both conditions met, apply "Double points".
5. Else, continue to evaluate other conditions.

## Verification
- Confirm "Double points" is applied when a = true and e = true.
- Validate subtotal threshold delegation to check-subtotal-threshold.

## Constraints / Guardrails
- Only evaluates a, e, and delegated d conditions.
- Assumes check-subtotal-threshold handles numeric validation.
- Does not handle b (membership), c (app order), or f (weekend) conditions.

## Output
Promotion label: "Double points" if a = true and e = true, otherwise continues to next condition.
