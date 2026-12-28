---
name: OD-od08-h20
description: |
  Applies promotion based on sequential condition evaluation using shared skill for condition logic.
---

# OD-od08-h20

## Purpose  
Determines the correct promotion for an order by evaluating conditions in sequence, leveraging a shared condition-evaluation skill.

## When to Use  
- When promotions are determined by evaluating conditions in a specific order.  
- When the logic for condition evaluation is shared across multiple instances.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: evaluating conditions in order | provides: sequential condition logic]  
1. Delegates condition evaluation to the shared skill, ensuring each fact is used exactly once.  
2. Applies the promotion associated with the first true condition (e.g., "Double points").  
3. Defaults to "No promotion" if no conditions are met.  

## Verification  
- Confirms the shared skill correctly evaluates conditions in order.  
- Validates that each fact is used exactly once across the three conditions.  
- Ensures the first true condition determines the promotion.  

## Constraints / Guardrails  
- Delegates to the shared skill for condition logic, maintaining consistency.  
- Preserves the requirement that each fact is used exactly once.  
- Ensures the first true condition takes precedence over later ones.  

## Output  
The promotion applied based on the first true condition (e.g., "Double points", "CNY 20 off", "Free shipping") or "No promotion" if none of the conditions are met.
