---
name: promotion-evaluation-framework
description: |
  Abstract framework for determining promotions based on ordered conditional logic
---

# Promotion Evaluation Framework

## Purpose  
Define the overarching process for selecting promotions by evaluating three ordered conditions using six boolean facts, prioritizing the first matching condition.

## When to Use  
When implementing or analyzing promotion selection logic that depends on a strict evaluation order of conditions using facts a-f.

## Inputs / Expected Context  
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)  
- Three distinct conditions (each combining 1-3 facts with AND/OR operators)  
- Four possible promotions: "Double points", "CNY 20 off", "Free shipping", "No promotion"  

## Workflow  
1. Evaluate conditions in strict sequential order  
2. For each condition:  
   a. Check if its fact combination evaluates to true  
   b. If true, apply the associated promotion and terminate evaluation  
3. If all conditions are false, apply the default "No promotion"  

## Verification  
Ensure:  
- Conditions are evaluated in the exact specified order  
- No condition overlaps with earlier ones in fact usage  
- Default is only applied when all conditions fail  

## Constraints / Guardrails  
- Condition evaluation order is non-negotiable  
- Each condition must use unique fact combinations  
- Default promotion applies only when no conditions are met  

## Output  
A structured promotion selection process that can be instantiated with specific condition-promotion mappings while maintaining the core evaluation logic
