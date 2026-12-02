---
name: HT-ht12-h10
description: |
  Evaluates conditions a-f in priority order to select hotel based on first true condition, with default applied if none are met
---

# HT-ht12-h10  

## Purpose  
Select a hotel based on the first true condition (a, b, c, d, e, f) evaluated in priority order, with the default applied if no conditions are met.  

## When to Use  
- When determining a hotel for a business trip based on specific criteria.  
- When conditions (a, b, c, d, e, f) are evaluated in order of priority.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
[reuse skill: ConditionEvaluator | when: evaluating conditions a-f | provides: hotel selection based on first true condition]  

## Verification  
- Confirm the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when no conditions are true.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
