---
name: OD-od04-h19
description: |
  Determines promotion based on first order status (a) and other conditions. Delegates first order check to FIRST_ORDER_PROMOTION.
---

# OD-od04-h19 Promotion Logic

## Purpose
Applies "Double points" promotion if the customer's first order (a) is true; otherwise checks membership (b) and app usage (c) for other promotions.

## When to Use
When evaluating promotions for an order, prioritizing the first order condition (a) as the first true condition.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status (Member)
- c: Order placed through app
- d: Subtotal ≥ 200 CNY
- e: Store-brand item included
- f: Order placed on Saturday/Sunday

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: check if a is true]
   - If a is true, apply "Double points" promotion.
   - If a is false, proceed to check next conditions.
2. If a is false, check if customer is a Member (b) and order placed on Saturday (f) → apply "Double points".
3. If none apply, check if order includes store-brand item (e) and subtotal ≥ 200 CNY (d) → apply "CNY 20 off".
4. If none apply, check if order is first order (a) and placed through app (c) → apply "Free shipping".
5. If all conditions fail, apply "No promotion".

## Verification
Confirm "Double points" is applied when a is true. Validate that subsequent conditions only trigger if a is false. Ensure "No promotion" is applied when all conditions fail.

## Constraints / Guardrails
- Only applies "Double points" when a is true or when b/f are true and a is false.
- Delegates to FIRST_ORDER_PROMOTION for a-checking logic.
- Does not evaluate other conditions if a is true.

## Output
"Double points" if a is true or b/f are true; "CNY 20 off" if d/e are true; "Free shipping" if a/c are true; otherwise "No promotion".
