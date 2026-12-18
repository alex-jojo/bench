---
name: OD-od02-h07
description: |
  Determines promotion using shared condition-evaluation logic with prioritized facts.
---

# OD-od02-h07 Promotion Evaluation

## Purpose
Selects the correct promotion by evaluating ordered conditions using the shared Condition-Evaluation-Logic skill, prioritizing app usage and subtotal thresholds.

## When to Use
When determining promotions for orders meeting specific fact combinations, with priority given to app orders and subtotals ≥ CNY 200.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Three ordered conditions structured to use each fact exactly once, with prioritization of c (app) and d (subtotal ≥200).

## Workflow
1. Define conditions:  
   - First condition: c (app) AND d (subtotal ≥200) → "CNY 20 off"  
   - Second condition: a (first order) AND b (member) → "Double points"  
   - Third condition: e (store-brand) OR f (weekend) → "Free shipping"  
2. [reuse skill: Condition-Evaluation-Logic | when: evaluating promotion conditions | provides: sequential condition-checking workflow]  
3. Apply promotion based on first true condition; default to "No promotion" if all conditions fail.

## Verification
Confirm promotion selection by validating:  
- Conditions use all six facts exactly once.  
- "CNY 20 off" is prioritized over other options when c and d are true.  
- "Double points" is only triggered if app/member conditions override earlier checks.  

## Constraints / Guardrails
- Conditions must strictly follow the defined order.  
- Cannot apply "Free shipping" unless all prior conditions fail.  
- Ensure facts are used exactly once across conditions.  

## Output
Promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the first true condition.
