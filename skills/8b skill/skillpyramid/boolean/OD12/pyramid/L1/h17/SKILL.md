---
name: OD-od12-h17
description: |
  Applies "Double points" promotion when the customer's first order (a = true) is detected, using shared condition evaluation logic.
---

# Promotion Decision for First Order

## Purpose
Apply "Double points" promotion when the customer's first order (a = true) is detected, using shared condition evaluation logic.

## When to Use
When evaluating promotions for a customer's first order, prioritizing condition a over other conditions.

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- Predefined condition order: a, b, c, d, e, f.

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: conditions a-f are checked | provides: first true condition name]
2. If the first true condition is "a", return "Double points".
3. If no conditions are true, return "No promotion".

## Verification
Confirm "Double points" is selected when a is the first true condition and no other conditions override it.

## Constraints / Guardrails
- Only evaluates condition a in this skill; other conditions are handled by dedicated skills.
- Maintains evaluation order as defined in Condition-Evaluation-In-Order.

## Output
"Double points" if a is the first true condition, otherwise "No promotion".
