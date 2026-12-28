---
name: Sequential-Condition-Evaluation-for-Promotions
description: |
  Evaluates three conditions in sequence using six distinct facts (a, b, c, d, e, f) exactly once. Applies the first true condition's promotion, defaulting to "No promotion" if none apply.
---

# Sequential-Condition-Evaluation-for-Promotions  

## Purpose  
Applies promotions based on a sequential evaluation of conditions, ensuring each of the six facts (a, b, c, d, e, f) is used exactly once across three conditions. The first true condition determines the promotion; otherwise, the default is used.  

## When to Use  
- When promotions are determined by evaluating conditions in a specific order.  
- When each of the six facts (a, b, c, d, e, f) must be used exactly once across three conditions.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (Saturday/Sunday).  
- Three conditions, each using a unique combination of facts.  

## Workflow  
1. **Evaluate Condition 1**: Check if the first condition (e.g., a or b, c or e, d or f) is true.  
   - If true, apply the promotion associated with this condition.  
2. **Evaluate Condition 2**: If Condition 1 is false, check the second condition.  
   - If true, apply the promotion associated with this condition.  
3. **Evaluate Condition 3**: If Conditions 1 and 2 are false, check the third condition.  
   - If true, apply the promotion associated with this condition.  
4. **Default**: If none of the three conditions are true, apply "No promotion".  

## Verification  
- Confirm that each of the six facts is used exactly once across the three conditions.  
- Validate that the first true condition in the evaluation order is applied.  
- Ensure the default "No promotion" is used when no conditions are met.  

## Constraints / Guardrails  
- Each fact (a, b, c, d, e, f) must be used exactly once across the three conditions.  
- Conditions must be evaluated in the specified order.  
- The promotion for each condition must be explicitly defined.  

## Output  
The promotion applied based on the first true condition (e.g., "Double points", "CNY 20 off", "Free shipping") or "No promotion" if none of the conditions are met.
