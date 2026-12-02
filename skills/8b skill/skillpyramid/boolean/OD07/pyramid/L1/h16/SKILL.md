---
name: OD-od07-h16
description: |
  Determines promotion using shared condition evaluation logic to select the first true condition.
---

# Promotion Decision with Condition Evaluation

## Purpose
Selects the correct promotion by leveraging shared condition evaluation logic to identify the first true condition.

## When to Use
When resolving promotions based on customer order attributes with condition precedence.

## Inputs / Expected Context
- Condition facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Reuse of Condition-Evaluation-Order skill for condition sequencing

## Workflow
1. [reuse skill: Condition-Evaluation-Order | when: condition sequence evaluation | provides: first true condition]
2. Use the output from Condition-Evaluation-Order to select the corresponding promotion:
   - If condition e (store-brand) is first true → "CNY 20 off"
   - If condition a (first order) is first true → "Double points"
   - If condition f (weekend) is first true → "Free shipping"
   - Default to "No promotion" if all conditions fail

## Verification
- Confirm promotion selection matches the first true condition from Condition-Evaluation-Order
- Validate "No promotion" is selected when all conditions fail

## Constraints / Guardrails
- Relies on strict condition evaluation order from Condition-Evaluation-Order
- Cannot modify condition precedence or logic
- Requires accurate condition truth values

## Output
Promotion label determined by the first true condition in the evaluation sequence
