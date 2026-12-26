---
name: OD-od11-h13
description: |
  Determine promotion eligibility when order subtotal < CNY 200 and not placed via app
---

# Order Promotion Evaluation (Special Case)

## Purpose  
Evaluate promotion eligibility for orders with subtotal < CNY 200 (¬d) and not placed via app (¬c), relying on shared condition evaluation logic.

## When to Use  
When analyzing orders that fail both d (subtotal ≥ 200) and c (app placement), requiring exclusion of promotions dependent on these facts while applying default logic.

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)
- Predefined condition order and promotion mappings (managed by shared skill)

## Workflow  
1. [reuse skill: promotion-condition-evaluation | when: order facts a,b,c,d,e,f | provides: promotion label]
2. Return the evaluated promotion label from the shared skill

## Verification  
Validate that the promotion result is "No promotion" when both d is false and c is false, confirming the shared evaluation logic applies the default correctly

## Constraints / Guardrails  
- Only applies to scenarios where d is false and c is false
- Relies entirely on shared promotion-condition-evaluation for logic
- Does not handle promotion labels or condition definitions directly

## Output  
"NO PROMOTION" label when conditions ¬d and ¬c prevent any promotion application
