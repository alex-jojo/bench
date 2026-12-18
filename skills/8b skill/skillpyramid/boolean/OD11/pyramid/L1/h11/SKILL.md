---
name: od-od11-h11
description: |
  Applies "Double points" promotion for first-time members using sequential condition evaluation
---

# Promotion Selection for First-Time Members

## Purpose
Applies "Double points" promotion to first-time members based on sequential condition evaluation.

## When to Use
When selecting promotions for customers with a first order (a) and membership (b).

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f | provides: promotion label]
2. If promotion is "Double points" (from condition a AND b), apply it
3. Otherwise, use the evaluated promotion from the shared logic

## Verification
Confirm "Double points" is applied when a and b are true, and other promotions are handled by the shared logic.

## Constraints / Guardrails
- Relies on condition-evaluation-logic for sequential condition checking
- Only applies "Double points" when a and b are true
- Default "No promotion" only applies if all conditions are false

## Output
The promotion label based on the first true condition or "No promotion" as default
