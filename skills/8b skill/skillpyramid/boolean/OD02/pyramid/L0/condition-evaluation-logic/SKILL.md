---
name: Condition-Evaluation-Logic
description: |
  Evaluates three ordered conditions using six facts (a, b, c, d, e, f) to determine the applicable promotion.
---

# Condition-Evaluation-Logic

## Purpose
Selects the correct promotion by evaluating three conditions in sequence, using each of the six facts (a, b, c, d, e, f) exactly once across the conditions. The first true condition determines the promotion, with a default if none apply.

## When to Use
When determining promotions based on order-specific facts and condition prioritization.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Three ordered conditions, each using a subset of the facts exactly once.

## Workflow
1. Evaluate the first condition: if true, apply the associated promotion.
2. If the first condition is false, evaluate the second condition: if true, apply the associated promotion.
3. If the second condition is false, evaluate the third condition: if true, apply the associated promotion.
4. If all three conditions are false, apply the default promotion ("No promotion").

## Verification
Confirm promotion selection by checking the order of conditions and ensuring each fact is used exactly once. Validate that the first true condition triggers the correct label.

## Constraints / Guardrails
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- Each of the six facts (a, b, c, d, e, f) must be used exactly once across the three conditions.
- Cannot apply a promotion if none of the conditions are met; default to "No promotion".

## Output
Promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the first true condition.

[reuse skill: Condition-Evaluation-Logic | when: condition evaluation required | provides: ordered condition checking with fact reuse]
