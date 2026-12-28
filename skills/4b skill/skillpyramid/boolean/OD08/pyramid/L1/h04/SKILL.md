---
name: OD-od08-h04
description: |
  Applies promotion based on sequential condition evaluation using shared logic for store-brand item scenarios.
---

# OD-od08-h04

## Purpose  
Applies promotion based on sequential condition evaluation using shared logic for store-brand item scenarios.

## When to Use  
- When promotions are determined by evaluating conditions in a specific order.  
- When the order includes a store-brand item (e is true) and sequential evaluation is required.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
[reuse skill: Sequential-Condition-Evaluation-for-Promotions | when: e is true | provides: promotion assignment]  
The skill delegates to the shared sequential evaluation logic when a store-brand item is present, ensuring the first true condition determines the promotion.  

## Verification  
- Confirm that the shared skill correctly evaluates conditions in order.  
- Validate that the promotion for the first true condition (e.g., "Double points") is applied.  

## Constraints / Guardrails  
- Delegates to the shared skill only when e (store-brand item) is true.  
- Assumes the shared skill correctly maps facts to promotions.  

## Output  
The promotion applied based on the first true condition (e.g., "Double points") or "No promotion" if none apply.
