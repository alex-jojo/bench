---
name: OD-od04-h16
description: |
  Determines "No promotion" when none of the three conditions are met, delegating to FIRST_ORDER_PROMOTION for first-order checks.
---

# OD-od04-h16

## Purpose
Applies "No promotion" when none of the three conditions are met, while delegating first-order checks to a specialized skill.

## When to Use
When the three conditions (a, b, c, d, e, f) are all false, or when the first-order condition (a) is true but other conditions override it.

## Inputs / Expected Context
- a: Customer's first order status (true/false)
- b: Membership status
- c: App usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item
- f: Order day (Saturday/Sunday)

## Workflow
1. [reuse skill: FIRST_ORDER_PROMOTION | when: a is true | provides: "Double points" promotion]
2. If the first-order condition (a) is false, check membership (b) or app usage (c).
3. If neither (b) nor (c) applies, check if subtotal (d) and store-brand item (e) are true.
4. If none of the three conditions are met, apply "No promotion".

## Verification
Confirm "No promotion" when all conditions are false. Validate that "Double points" is applied when a is true and other conditions are irrelevant.

## Constraints / Guardrails
- Only applies when a is false and other conditions are not met.
- Delegates first-order checks to FIRST_ORDER_PROMOTION for clarity and reusability.

## Output
"Double points" if a is true; otherwise, "No promotion" if none of the three conditions are met.
