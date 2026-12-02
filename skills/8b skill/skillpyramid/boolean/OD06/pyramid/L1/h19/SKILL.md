---
name: od-od06-h19
description: |
  Applies "Double points" promotion by delegating condition evaluation to the shared condition-evaluation-logic skill
---

# Double Points Promotion Rule

## Purpose
Applies the "Double points" promotion when the customer's first order condition is met, delegating condition evaluation to the shared condition-evaluation-logic skill.

## When to Use
- When evaluating promotions for first-time orders
- When "Double points" should override other conditions
- When conditions must be evaluated in sequence using shared logic

## Inputs / Expected Context
- Condition `a` (first order) = true
- Conditions `d` (subtotal ≥ 200) and `f` (Saturday/Sunday) as potential alternatives
- Default promotion "No promotion" when all conditions are false

## Workflow
1. [reuse skill: condition-evaluation-logic | when: a = true | provides: first true condition promotion]
2. If condition `a` is true, apply "Double points" promotion
3. If false, evaluate subsequent conditions `d` and `f`
4. If all conditions are false, apply default promotion "No promotion"

## Verification
- Confirm "Double points" is applied when `a` = true
- Validate conditions are evaluated in sequence using shared logic
- Ensure default promotion is used when all conditions are false

## Constraints / Guardrails
- Condition order must follow a → d → f
- Each of the six facts (a, b, c, d, e, f) must appear exactly once across conditions
- "Double points" takes precedence over other promotions when `a` = true
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or the default promotion
