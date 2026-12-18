---
name: od-od11-h02
description: |
  Applies "Double points" promotion for first-time members using shared condition evaluation logic
---

# Promotion Application for First-Time Members

## Purpose
Applies the "Double points" promotion when conditions a (first order) or b (member) are met, using shared condition evaluation logic.

## When to Use
When evaluating promotions for first-time members with membership status.

## Inputs / Expected Context
- Conditions a (first order), b (member)
- Promotion options: "Double points", "No promotion"
- Reuse of condition-evaluation-logic for ordered condition checking

## Workflow
1. [reuse skill: condition-evaluation-logic | when: a or b | provides: ordered condition check]
2. If the first true condition is a or b, apply "Double points"
3. If no conditions are met, default to "No promotion" per shared logic

## Verification
Confirm "Double points" is applied when a or b are true in priority order. Validate default behavior when conditions are unmet.

## Constraints / Guardrails
- Relies on condition-evaluation-logic for ordered condition checking
- Assumes "Double points" applies to first-time members (a or b)
- Feedback from H02 rules out "Free shipping" but does not confirm "Double points" definitively

## Output
Promotion label "Double points" if conditions a or b are met in priority order, otherwise "No promotion"
