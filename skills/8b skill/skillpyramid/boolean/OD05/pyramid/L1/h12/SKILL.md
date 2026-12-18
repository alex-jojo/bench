---
name: od-od05-h12
description: |
  Determines promotion when first order (a) triggers "Double points" using shared condition evaluation logic.
---

# OD-od05-h12 Promotion Checker

## Purpose
Check if a customer's first order (a) triggers "Double points" promotion using shared condition evaluation logic.

## When to Use
When assessing promotions for customers placing their first order.

## Inputs / Expected Context
- `a` (boolean): Customer's first order
- `condition-priority-evaluator` (skill): Shared condition evaluation logic

## Workflow
1. [reuse skill: condition-priority-evaluator | when: a=1 | provides: promotion priority check]
2. If the evaluator returns "Double points", apply this promotion
3. Otherwise, follow the evaluator's default behavior

## Verification
Confirm the promotion matches the shared condition evaluation priority when a=1.

## Constraints / Guardrails
- Only applies when a is true
- Relies on condition-priority-evaluator for condition ordering
- Does not handle other promotion conditions (b, c, d, e, f)

## Output
The promotion label "Double points" when a=1, otherwise follows condition-priority-evaluator's result
