---
name: OD-od08-h14
description: |
  Applies "Free shipping" promotion when merchandise subtotal ≥ 200 CNY, delegating condition evaluation to a reusable framework.
---

# OD-od08-h14

## Purpose  
Applies "Free shipping" promotion when merchandise subtotal meets threshold, leveraging a reusable condition evaluation framework.

## When to Use  
- When promotions are determined by evaluating conditions in a specific order.  
- When the "Free shipping" promotion is tied to merchandise subtotal ≥ 200 CNY.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- The Sequential-Condition-Evaluation-for-Promotions skill for condition evaluation.  

## Workflow  
1. [reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: all six facts provided | provides: promotion assignment]  
2. If "Free shipping" is determined via condition d (subtotal ≥ 200), apply it.  
3. Otherwise, follow the framework's default logic.  

## Verification  
- Confirm that the Sequential skill evaluates all six facts exactly once.  
- Validate that "Free shipping" is applied when d is true.  
- Ensure the default "No promotion" is used when no conditions are met.  

## Constraints / Guardrails  
- The Sequential skill must be used for condition evaluation.  
- The promotion for condition d must be explicitly defined as "Free shipping".  
- All six facts must be used exactly once across the framework.  

## Output  
The promotion applied based on the first true condition (e.g., "Free shipping") or "No promotion" if none of the conditions are met.
