---
name: promotion-evaluation-logic
description: |
  Abstract skill for evaluating promotions based on ordered conditions
---

# Promotion Evaluation Logic  

## Purpose  
Evaluate three ordered conditions using facts a-f to determine the applicable promotion, prioritizing the first true condition.  

## When to Use  
When selecting a promotion for an order based on predefined condition priorities and fact combinations.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)  
- Three ordered conditions (each combining 1-3 facts with AND/OR)  
- Four possible promotions: "Double points", "CNY 20 off", "Free shipping", "No promotion"  

## Workflow  
1. Evaluate the first condition (combination of facts) in order. If true, apply the associated promotion.  
2. If false, proceed to the second condition. If true, apply its promotion.  
3. If false, evaluate the third condition. If true, apply its promotion.  
4. If all conditions are false, apply the default "No promotion".  

## Verification  
Confirm the first true condition matches the applied promotion and that no higher-priority condition was skipped.  

## Constraints / Guardrails  
- Conditions must be evaluated in strict order.  
- Each condition must use unique fact combinations not overlapping with earlier conditions.  
- Default "No promotion" applies only when all three conditions are false.  

## Output  
One of the four promotions: "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on the first true condition.
