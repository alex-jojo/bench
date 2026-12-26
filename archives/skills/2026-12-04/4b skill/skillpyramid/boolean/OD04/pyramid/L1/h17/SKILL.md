---
name: OD-od04-h17
description: |
  Applies "No promotion" when none of the three conditions are met. Delegates first-order check to FIRST_ORDER_PROMOTION.
---

# OD-od04-h17

## Purpose
Applies "No promotion" when none of the three conditions are satisfied. Delegates first-order check to FIRST_ORDER_PROMOTION.

## When to Use
When the order does not meet any of the three conditions (a, b/c, or d/f), and no other promotions apply.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status
- c: App usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Weekend (Saturday/Sunday)

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a | provides: "Double points"]  
   - If a is true, apply "Double points" promotion.
2. If the above condition fails, check other conditions:
   - Check if (b OR c) is true for "CNY 20 off".
   - Check if (d AND f) is true for "Free shipping".
3. If none of the conditions are met, apply "No promotion".

## Verification
Confirm "No promotion" is applied when all three conditions (a, b/c, d/f) are false. Validate against feedback where "Double points" was incorrectly submitted.

## Constraints / Guardrails
- Only applies when none of the three conditions are met.
- Delegates first-order check to FIRST_ORDER_PROMOTION; does not re-implement logic.
- Ensures "No promotion" is the fallback when all conditions fail.

## Output
"No promotion" if none of the three conditions are met; otherwise delegates to other promotions.
