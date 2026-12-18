---
name: OD-od02-h20
description: |
  Applies "Double points" promotion when the first true condition in the evaluation sequence is condition c (order through app).
---

# OD-od02-h20

## Purpose
Applies the "Double points" promotion when condition c (order placed through the app) is the first true condition in the evaluation sequence.

## When to Use
When determining promotions for orders where condition c is the first true condition in the evaluation sequence.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Three ordered conditions using the six facts exactly once.

## Workflow
[reuse skill: Condition-Evaluation-Logic | when: condition c is true | provides: promotion selection based on condition order]  
If the first true condition in the evaluation sequence is condition c, apply "Double points" promotion.

## Verification
Confirm "Double points" is applied only when condition c is the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Must use Condition-Evaluation-Logic for condition ordering and fact usage.
- Cannot apply "Double points" if condition c is not the first true condition.

## Output
Promotion label: "Double points" when condition c is the first true condition in the evaluation sequence.
