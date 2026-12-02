---
name: OD-od04-h10
description: |
  Evaluates order conditions to determine applicable promotion, delegating to FIRST_ORDER_PROMOTION for first-order checks.
---

# ORDER PROMOTION EVALUATOR

## Purpose
Applies promotions based on order conditions, prioritizing first-order status (a) via FIRST_ORDER_PROMOTION.

## When to Use
When evaluating promotions for an order, first check if the customer's first order (a) is true. If not, proceed to check other conditions.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status (Member)
- c: App usage
- e: Store-brand item
- f: Order day (Saturday/Sunday)

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points" promotion]
2. If a is false, check if any of the following conditions apply:
   - b (Member) and c (App) → "Double points"
   - e (Store-brand item) and f (Saturday) → "Free shipping"
   - d (Subtotal ≥ 200) → "CNY 20 off"
3. If none apply, default to "No promotion".

## Verification
Confirm "Double points" is applied when a is true. Validate that other conditions are checked only when a is false.

## Constraints / Guardrails
- Only applies FIRST_ORDER_PROMOTION when a is explicitly true.
- Delegates to other promotions only when a is false.
- Ensures no conflicting promotions are applied.

## Output
"Double points" if a is true; otherwise, applies "CNY 20 off", "Free shipping", or "No promotion" based on other conditions.
