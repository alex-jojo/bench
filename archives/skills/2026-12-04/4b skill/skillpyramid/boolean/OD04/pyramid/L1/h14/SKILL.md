---
name: OD-od04-h14
description: |
  Applies promotion based on order conditions, delegating to FIRST_ORDER_PROMOTION for first-order checks.
---

# ORDER PROMOTION LOGIC

## Purpose
Applies promotion rules based on order conditions, prioritizing first-order status (a) and delegating to specialized skills for other checks.

## When to Use
When evaluating promotions for an order, first check if it's a first-order (a), then check membership (b) or app usage (c), followed by weekend placement (f), defaulting to "No promotion".

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status (Member)
- c: Order placed via app
- d: Subtotal ≥ 200
- e: Store-brand item
- f: Order placed on weekend

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a | provides: "Double points" if a is true]
2. If a is false, check if b (membership) is true → apply "CNY 20 off".
3. If b is false, check if c (app usage) is true → apply "Free shipping".
4. If all conditions fail, default to "No promotion".

## Verification
Confirm "Double points" when a is true. Validate "CNY 20 off" for membership, "Free shipping" for app usage, and "No promotion" when none apply.

## Constraints / Guardrails
- Only applies "Double points" when a is true; does not evaluate other conditions.
- Delegates to FIRST_ORDER_PROMOTION for first-order checks.
- Ensures all six facts (a–f) are used exactly once across conditions.

## Output
"Double points" if a is true; otherwise, "CNY 20 off" for b, "Free shipping" for c, or "No promotion" if all conditions fail.
