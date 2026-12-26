---
name: OD-od07-h13
description: |
  Determines promotion for instance H13 by evaluating conditions in sequence and applying the first true condition.
---

# OD-od07-h13 Promotion Decision

## Purpose
Applies the correct promotion based on condition evaluation order for instance H13.

## When to Use
When resolving promotions for orders where condition f (Saturday) is true and other conditions are false.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Evaluation order of conditions (a → b → c → d → e → f)

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: conditions are evaluated | provides: first true condition promotion]
2. Use the result from Condition-Evaluation-Order to determine the promotion label.

## Verification
- Confirm the promotion is not "No promotion" when condition f is true.
- Validate the first true condition triggers the correct promotion.

## Constraints / Guardrails
- Must use the Condition-Evaluation-Order skill for condition prioritization.
- Cannot modify condition evaluation order or logic.

## Output
Promotion label determined by the first true condition in the evaluation sequence.
