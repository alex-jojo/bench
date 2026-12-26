---
name: promotion-condition-evaluator
description: |
  Evaluates three ordered conditions using six distinct facts (a-f) with AND/OR logic to select the first applicable promotion, defaulting to "No promotion" if all conditions fail.
---

# Promotion Condition Evaluator

## Purpose
Select the correct promotion by evaluating three ordered conditions composed of facts a-f, applying the first true condition and falling back to "No promotion" when all conditions fail.

## When to Use
When determining which promotion applies based on customer order attributes (first order, membership, app usage, subtotal, store-brand items, weekend orders).

## Inputs / Expected Context
- Six binary facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)
- Three pre-defined conditions with fact combinations (each fact used exactly once across conditions)
- Four possible promotion labels: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Evaluate condition 1 using 1-3 facts with AND/OR logic
2. If condition 1 is true, apply corresponding promotion
3. If condition 1 is false, evaluate condition 2 using remaining facts
4. If condition 2 is true, apply corresponding promotion
5. If condition 2 is false, evaluate condition 3 using remaining facts
6. If condition 3 is true, apply corresponding promotion
7. If all conditions fail, apply default "No promotion"

## Verification
Confirm that the evaluation follows strict order, uses each fact exactly once across conditions, and applies the first true condition's mapped promotion.

## Constraints / Guardrails
- Each of the six facts must be used exactly once across the three conditions
- Conditions must be evaluated in fixed order
- Promotion labels are mapped through empirical validation
- No promotion is applied if all conditions fail

## Output
The correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the first true condition evaluation.
