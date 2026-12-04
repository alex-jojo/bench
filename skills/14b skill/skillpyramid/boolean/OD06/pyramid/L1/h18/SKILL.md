---
name: OD-od06-h18
description: |
  Apply **Double points** for **Member** app orders using condition evaluation framework
---

# Apply Double Points for Member App Orders  

## Purpose  
Apply "Double points" promotion when conditions **b (Member)** and **c (App)** are true, using a shared condition evaluation framework  

## When to Use  
- When evaluating promotions for **Member** app orders (conditions b and c)  
- When ensuring "Double points" takes priority over other promotions like "Free shipping"  

## Inputs / Expected Context  
- Boolean flags for the six facts (a-f)  
- Three ordered conditions:  
  1. **b AND c** (Member + App) → "Double points"  
  2. **b AND d AND e** (Member + subtotal ≥ CNY200 + store-brand) → "CNY 20 off"  
  3. **a AND d AND e** (First order + subtotal ≥ CNY200 + store-brand) → "Free shipping"  
- Default promotion: "No promotion"  

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: evaluating promotion conditions | provides: first applicable promotion]  
1. Pass the six facts (a-f), the three ordered conditions, and the default to the shared evaluation framework  
2. The framework checks conditions in priority order and returns the first applicable promotion  
3. If "Double points" is returned, apply it and stop further evaluation  

## Verification  
Confirm that the first true condition was **b AND c** (Member + App) and that "Double points" was applied before other promotions  

## Constraints / Guardrails  
- Conditions must be ordered with **b AND c** as the highest priority  
- Default is only used when all conditions fail  
- Assumes no conflicting promotions are triggered after "Double points"  

## Output  
"Double points" promotion applied when conditions **b** and **c** are true, or default "No promotion" if all conditions fail
