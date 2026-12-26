---
name: ordered-condition-promotion-evaluator
description: |
  Determines promotion by delegating to specific condition-evaluation logic
---

# Promotion Evaluation Logic

## Purpose
Determine the correct promotion by sequentially evaluating conditions and applying the first true condition. Defaults to "No promotion" if none are met.

## When to Use
When assessing promotions based on ordered conditions a, b, c, d, e, f. Conditions are evaluated in sequence, with the first true condition determining the promotion.

## Inputs / Expected Context
- Facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Promotion options: "Double points", "CNY 20 off", "Free shipping"
- Default promotion: "No promotion"

## Workflow
[reuse skill: od-od03-h20 | when: conditions are evaluated in sequence | provides: promotion determination]

## Verification
- Confirm the first true condition's promotion is applied.  
- Validate that the default ("No promotion") is used when all conditions are false.  
- Ensure conditions are evaluated in the specified order.

## Constraints / Guardrails
- Conditions must be explicitly ordered in the task structure.  
- Only the first true condition's promotion is applied; subsequent conditions are ignored.  
- The default applies only when all conditions are false, even if some facts are true.  

## Output
The promotion label based on the first true condition or the default ("No promotion").
