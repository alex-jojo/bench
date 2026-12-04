---
name: evaluate-conditions-and-apply-promotion
description: |
  **Core logic for evaluating ordered conditions and applying promotions**
---

# Evaluate Conditions and Apply Promotion  

## Purpose  
Evaluate three ordered conditions using six distinct facts (a-f), applying the first true condition and falling back to a default promotion if none apply.  

## When to Use  
When determining which promotion to apply based on a set of predefined, ordered conditions involving facts a-f.  

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)  
- Three ordered conditions (each using 1-3 facts)  
- A default promotion label  

## Workflow  
1. [reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating promotion conditions | provides: core condition evaluation logic]  
2. Check if the first condition is true (using its defined facts).  
3. If true, apply the associated promotion and stop evaluation.  
4. If false, check the second condition.  
5. If true, apply its promotion and stop.  
6. If false, check the third condition.  
7. If true, apply its promotion and stop.  
8. If all conditions are false, apply the default promotion.  

## Verification  
Confirm that the correct promotion is applied based on the first true condition or default, ensuring all six facts are used exactly once across the three conditions.  

## Constraints / Guardrails  
- Each condition must use unique combinations of facts (no overlapping facts between conditions).  
- All six facts must be consumed exactly once across the three conditions.  
- The order of conditions is critical; earlier conditions override later ones.  

## Output  
The applied promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion").
