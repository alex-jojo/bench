---
name: OD-od01-h06
description: |
  Delegates to evaluate-promotion-conditions when all six conditions (a-f) are false, applying the 'No promotion' default.
---

# OD-od01-h06: No Promotion Default

## Purpose
Applies the default "No promotion" when none of the six conditions (a-f) are satisfied by delegating to the condition evaluation skill.

## When to Use
- When an order does not meet any of the six conditions (a-f) for promotions.
- When the promotion logic defaults to "No promotion" after evaluating all conditions.

## Inputs / Expected Context
- Order facts: a (first order), b (membership), c (app usage), d (subtotal ≥ 200), e (store-brand item), f (weekend).
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion".

## Workflow
[reuse skill: evaluate-promotion-conditions | when: all six facts (a-f) are false | provides: "No promotion" result]

## Verification
- Confirm the reuse skill returns "No promotion" when all six conditions (a-f) are false.
- Validate that the reuse skill's logic correctly skips all conditions and applies the default.

## Constraints / Guardrails
- Only applies "No promotion" if all six conditions (a-f) are false.
- Depends on the evaluate-promotion-conditions skill to correctly evaluate conditions in order.
- Assumes the evaluate-promotion-conditions skill is properly implemented with the specified logic.

## Output
The promotion applied based on the first true condition in the sequence, or "No promotion" if all conditions are false.
