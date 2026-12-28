---
name: OD-od11-h07
description: |
  Applies "Double points" promotion for orders with store-brand items or placed on weekends. Overrides with "CNY 20 off" when applicable.
---

# OD-od11-h07: Double Points for Store-Brand or Weekend Orders

## Purpose
Applies "Double points" promotion for orders with store-brand items or placed on weekends. Overrides with "CNY 20 off" when applicable.

## When to Use
- When order includes store-brand item (e) or is placed on Saturday (f)
- If "CNY 20 off" conditions (d and e) are also met, prioritizes that promotion

## Inputs / Expected Context
- d: Subtotal ≥ CNY 200
- e: Store-brand item included
- f: Order placed on Saturday/Sunday

## Workflow
1. [reuse skill: cny-20-off-store-brand | when: d and e | provides: CNY 20 off]
2. If not applicable, check if e (store-brand) OR f (Saturday) → apply "Double points"
3. If none apply, use "No promotion"

## Verification
- Confirm d and e for "CNY 20 off" promotion
- Validate e OR f for "Double points"
- Ensure "No promotion" is used when no conditions are met

## Constraints / Guardrails
- Prioritizes "CNY 20 off" over "Double points" when both conditions are met
- Does not interfere with other promotions (e.g., membership discounts)
- Requires explicit context for d, e, and f

## Output
"Double points" promotion applied when e OR f is true. "CNY 20 off" applied when d and e are true. "No promotion" otherwise.
