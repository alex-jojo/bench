---
name: od-od06-h05
description: |
  Apply "Free shipping" promotion for Member + weekend orders, with condition priority hierarchy
---

# Member Weekend Free Shipping Promotion

## Purpose  
Apply "Free shipping" promotion when a customer is a Member and places an order on Saturday/Sunday, with priority over other conditions like Member + subtotal ≥ CNY 200

## When to Use  
- When evaluating promotions for a Member placing an order on Saturday/Sunday  
- When the "Free shipping" promotion needs to override other potential promotions  
- When the six facts (a-f) are available for condition evaluation  

## Inputs / Expected Context  
- Boolean flags for facts a (first order), b (Member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend)  
- Three ordered conditions:  
  1. b AND f → "Free shipping"  
  2. b AND d → "CNY 20 off"  
  3. a AND d AND e → "Double points"  

## Workflow  
[reuse skill: evaluate-ordered-conditions-with-priority-hierarchy | when: evaluating promotion conditions | provides: promotion evaluation framework]  
1. Pass the six facts (a-f) and the three ordered conditions to the shared evaluation framework  
2. The framework will check conditions in priority order (b+f > b+d > a+d+e) and return the first applicable promotion  
3. If all conditions fail, the default "No promotion" will be applied  

## Verification  
Confirm that the shared evaluation framework correctly applies the first true condition (b+f, b+d, a+d+e) or defaults to "No promotion" when all conditions fail  

## Constraints / Guardrails  
- Conditions must be checked in strict order (b+f > b+d > a+d+e)  
- Default is only applied when all three conditions are explicitly false  
- Assumes the six facts (a-f) are correctly evaluated  

## Output  
The first applicable promotion label ("Free shipping", "CNY 20 off", "Double points", or "No promotion") based on condition evaluation hierarchy
