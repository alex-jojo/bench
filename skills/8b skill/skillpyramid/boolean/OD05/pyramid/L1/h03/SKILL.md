---
name: od-od05-h03
description: |
  Determines promotion based on condition priority evaluation using shared logic.
---

# Promotion Decision Maker

## Purpose
Apply the correct promotion by evaluating conditions in priority order using shared logic.

## When to Use
When determining promotions based on customer order characteristics and condition priority rules.

## Inputs / Expected Context
- `a` (boolean): First order
- `d` (boolean): Subtotal ≥ CNY 200
- `f` (boolean): Order placed on Saturday/Sunday
- `b` (boolean): Membership status
- `e` (boolean): Store-brand item

## Workflow
1. [reuse skill: condition-priority-evaluator | when: evaluating promotion conditions | provides: prioritized condition check]
2. Return the promotion label directly from the condition-priority-evaluator result

## Verification
Confirm the promotion matches the output of the condition-priority-evaluator skill.

## Constraints / Guardrails
- Must use the shared condition-priority-evaluator skill for consistent evaluation
- Does not handle condition combinations (e.g., `a AND b`)
- Default applies only when all conditions are false

## Output
The promotion label based on the first true condition: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
