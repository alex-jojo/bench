---
name: od-od07-h14
description: |
  Determines promotion based on condition evaluation order, delegating condition checking to a shared skill.
---

# Promotion Decision for Store-Brand and Weekend Orders

## Purpose
Selects the correct promotion by evaluating conditions through a shared evaluation process.

## When to Use
When resolving promotions for orders containing store-brand items and placed on weekends.

## Inputs / Expected Context
- Condition facts e (store-brand) and f (weekend)
- Access to shared condition evaluation logic

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions a-f are evaluated | provides: first true condition]
2. If the first true condition is e (store-brand), apply "CNY 20 off".
3. If the first true condition is f (weekend), apply "Free shipping".
4. If no conditions are met, apply default "No promotion".

## Verification
- Confirm promotion matches the first true condition from the shared evaluation.
- Validate "No promotion" when all conditions are false.

## Constraints / Guardrails
- Relies on accurate shared condition evaluation order.
- Cannot override condition precedence or modify condition logic.
- Requires correct mapping of conditions to promotions in downstream logic.

## Output
Promotion label determined by the first true condition in the evaluation sequence.
