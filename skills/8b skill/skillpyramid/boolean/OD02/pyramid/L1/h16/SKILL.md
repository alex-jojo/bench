---
name: OD-od02-h16
description: |
  Applies the "Double points" promotion based on specific order conditions, using a shared condition evaluation workflow.
---

# OD-od02-h16

## Purpose
Applies the "Double points" promotion based on specific order conditions, using a shared condition evaluation workflow.

## When to Use
When determining promotions for first-time orders with a subtotal threshold.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Conditions defined in the shared logic for promotion selection.

## Workflow
1. [reuse skill: Condition-Evaluation-Logic | when: a and d | provides: condition check]
2. If the first condition (a and d) is true, apply "Double points".
3. If false, evaluate subsequent conditions (defined in shared logic).
4. Default to "No promotion" if all conditions fail.

## Verification
Confirm promotion selection by checking condition order and fact usage. Validate that a and d are the first condition met.

## Constraints / Guardrails
- Conditions must align with shared logic's fact usage requirements.
- Prioritize a and d for "Double points" as per observed validation.

## Output
Promotion label: "Double points" if a and d are true, otherwise determined by shared logic.
