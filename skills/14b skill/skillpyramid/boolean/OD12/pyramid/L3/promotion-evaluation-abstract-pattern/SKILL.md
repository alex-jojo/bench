---
name: promotion-evaluation-abstract-pattern
description: |
  High-level pattern for evaluating promotions using ordered conditional logic with six boolean facts
---

# Promotion Evaluation Abstract Pattern

## Purpose  
Define the overarching structure for selecting promotions by evaluating three ordered conditions using six boolean facts (a-f), prioritizing the first matching condition.

## When to Use  
When designing or analyzing promotion selection systems that rely on sequential condition evaluation with fact-based decision making.

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)  
- Three distinct conditions (each combining 1-3 facts with AND/OR operators)  
- Four possible promotions: "Double points", "CNY 20 off", "Free shipping", "No promotion"  

## Workflow  
1. Define three ordered conditions using the six facts  
2. Evaluate conditions sequentially:  
   a. Check if the first condition's fact combination is true  
   b. If true, apply the associated promotion and terminate evaluation  
   c. If false, proceed to the next condition in sequence  
3. If all conditions are false, apply the default "No promotion"  

## Verification  
Ensure:  
- Conditions are evaluated in the exact specified order  
- No condition overlaps with earlier ones in fact usage  
- Default is only applied when all conditions fail  

## Constraints / Guardrails  
- Evaluation order is non-negotiable  
- Each condition must use unique fact combinations  
- Default promotion applies only when no conditions are met  

## Output  
A structured promotion selection framework that can be instantiated with specific condition-promotion mappings while maintaining the core evaluation logic
