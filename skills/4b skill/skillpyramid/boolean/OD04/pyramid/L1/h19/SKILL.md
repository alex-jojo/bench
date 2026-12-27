---
name: OD-od04-h19
description: |
  **Skill:**
---

**Skill:**  
Applies "Double points" promotion if the customer is a first-time orderer (a). If not, checks other conditions (b, c, d, e, f) in order. The promotion is determined by the first true condition, with "Double points" prioritized for first-time orders.

# Check First Order for Double Points

## Purpose
Identifies if the customer is a first-time orderer and applies the "Double points" promotion. If not, evaluates other conditions for applicable promotions.

## When to Use
When determining the promotion for an order, prioritizing first-time order status (a) before other conditions.

## Inputs / Expected Context
- `a`: Boolean indicating if the customer is a first-time orderer (prior_completed_orders = 0).
- `b`: Membership status ("Member").
- `c`: Order placed via app.
- `d`: Subtotal ≥ CNY 200.
- `e`: Order includes store-brand item.
- `f`: Order placed on Saturday/Sunday.

## Workflow
1. Check if the customer is a first-time orderer (a = true).
2. If true, [reuse skill: check-first-order-for-double-points | when: a = true | provides: "Double points" promotion].
3. If false, check other conditions (b, c, d, e, f) in order.
4. Apply the first true condition's promotion; if none, use default "No promotion".

## Verification
Confirm "Double points" is applied when a = true. Validate that other conditions (b, c, d, e, f) are evaluated only if a is false.

## Constraints / Guardrails
- Only applies "Double points" when a = true.
- Does not override other conditions if they are checked later in the logic.
- Assumes other skills handle b, c, d, e, f appropriately.

## Output
"Double points" promotion if a = true; otherwise, applies first true condition (b, c, d, e, f) or default "No promotion".
