---
name: OD-od08-h07
description: |
  Applies "Free shipping" promotion when order is placed on Saturday/Sunday (f), delegating condition evaluation to Sequential-Condition-Evaluation-for-Promotions.
---

# OD-od08-h07

## Purpose  
Applies "Free shipping" promotion when the order is placed on Saturday or Sunday (f), leveraging a reusable condition-evaluation framework.

## When to Use  
- When the promotion depends on a weekend order (Saturday/Sunday).  
- When condition evaluation requires sequential checks of six distinct facts (a, b, c, d, e, f).  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: a, b, c, d, e, f used exactly once | provides: promotion based on first true condition]  
1. If the order is placed on Saturday or Sunday (f), apply "Free shipping".  
2. Otherwise, evaluate subsequent conditions in sequence.  

## Verification  
- Confirm that the first true condition (e.g., f) triggers the correct promotion.  
- Validate that all six facts are used exactly once across conditions.  

## Constraints / Guardrails  
- The condition-evaluation framework must prioritize the first true condition.  
- The "Free shipping" promotion is applied only when f is true.  

## Output  
"Free shipping" if the order is placed on Saturday/Sunday (f), otherwise the result of the condition-evaluation framework.
