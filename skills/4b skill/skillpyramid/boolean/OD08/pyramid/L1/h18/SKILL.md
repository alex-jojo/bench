---
name: OD-od08-h18
description: |
  Applies "CNY 20 off" promotion for Saturday orders, delegating condition evaluation to a shared skill.
---

# OD-od08-h18

## Purpose  
Applies "CNY 20 off" promotion when an order is placed on Saturday, leveraging a shared condition evaluation skill for promotion logic.

## When to Use  
- When the promotion depends on Saturday orders.  
- When condition evaluation needs to follow a specific order with six distinct facts.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: evaluating conditions in order | provides: sequential evaluation with six facts]  
The shared skill handles condition prioritization, ensuring the first true condition (e.g., Saturday) triggers the appropriate promotion.  

## Verification  
- Confirm the shared skill correctly evaluates conditions in order.  
- Validate "CNY 20 off" is applied when Saturday is true and other conditions are false.  

## Constraints / Guardrails  
- Delegates condition evaluation to the shared skill; manual checks are removed.  
- Assumes the shared skill correctly maps facts to promotions.  

## Output  
The promotion applied based on the shared skill's evaluation (e.g., "CNY 20 off") or "No promotion" if no conditions are met.
