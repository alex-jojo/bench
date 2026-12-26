---
name: od-od10-h02
description: |
  Determine promotion based on ordered conditions using sequential evaluation
---

# Determine Promotion with Sequential Condition Checks

## Purpose
Select the applicable promotion by evaluating conditions in a specified order and applying the first true condition's promotion.

## When to Use
When selecting a promotion based on a set of ordered conditions and a default fallback, specifically for orders containing store-brand items and placed on weekends.

## Inputs / Expected Context
- Three ordered conditions: (e AND f), (d AND c), and (a OR b)
- Default promotion label "No promotion"
- Facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday/Sunday)

## Workflow
[reuse skill: evaluate-conditions-sequentially | when: conditions are evaluated in order | provides: first true condition's promotion]

## Verification
- Confirm "Free shipping" is applied when e and f are true
- Validate "CNY 20 off" when d and c are true
- Ensure "Double points" for a or b
- Confirm "No promotion" when all conditions fail

## Constraints / Guardrails
- Conditions must be explicitly ordered as (e AND f) → (d AND c) → (a OR b)
- Default must be specified for all condition combinations
- Feedback ruling out "Double points" confirms the first true condition was not related to membership or first-order status

## Output
The promotion label determined by the first true condition or the default
