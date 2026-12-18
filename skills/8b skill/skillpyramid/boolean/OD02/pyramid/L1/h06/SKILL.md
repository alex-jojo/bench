---
name: OD-od02-h06
description: |
  Applies "Double points" promotion when the customer has no prior orders (a = true) using the shared condition evaluation workflow.
---

# OD-od02-h06: First Order Double Points

## Purpose
Applies the "Double points" promotion when the customer has no prior orders (a = true) by leveraging the shared condition evaluation workflow.

## When to Use
When determining promotions for customers with no prior completed orders (a = true) and the first condition in the evaluation sequence.

## Inputs / Expected Context
- Boolean fact `a` (first order) must be true.
- Access to the shared condition evaluation logic for sequential condition checking.

## Workflow
1. Check if `a = true` (first order).
2. [reuse skill: Condition-Evaluation-Logic | when: a = true | provides: promotion selection]
3. If the shared logic identifies `a` as the first true condition, apply "Double points" as the promotion.

## Verification
Confirm "Double points" is selected when `a = true` and other conditions are not evaluated. Validate that the shared logic correctly prioritizes `a` as the first condition.

## Constraints / Guardrails
- Only valid when `a = true`; other conditions (b, c, d, e, f) are handled by the shared logic.
- Cannot apply promotions if `a = false` without evaluating subsequent conditions via the shared logic.

## Output
Promotion label: "Double points" when `a = true`, otherwise delegates to shared logic for further evaluation.
