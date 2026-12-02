---
name: OD-od08-h17
description: |
  Determines the promotion for a first-order condition, delegating to the shared "Double points" logic.
---

# OD-od08-h17

## Purpose
Applies the "Double points" promotion logic when the first condition (a) is met, delegating to the shared skill.

## When to Use
- When the order is the first (a) and meets the criteria for the shared "Double points" promotion.

## Inputs / Expected Context
- Order details: a (first order), b (member), c (app), d (subtotal), e (store-brand item), f (order day)

## Workflow
1. Check if the order is the first (a) and placed via the app (c). 
2. [reuse skill: apply-double-points-based-on-conditions | when: a and c | provides: promotion logic]
3. The shared skill evaluates the three conditions (e, b+d, a+c) in order and applies "Double points" if any are met.
4. If none of the conditions are met, the default is "No promotion".

## Verification
- Confirm the shared skill correctly evaluates the three conditions in sequence.
- Ensure the first condition (a) is properly checked before other conditions.

## Constraints / Guardrails
- The shared skill must evaluate conditions in strict order (e → b+d → a+c).
- The first condition (a) is checked before delegating to the shared skill.
- No conflicting promotions apply when multiple conditions are true.

## Output
"Double points" if any of the three conditions are met; otherwise "No promotion".
