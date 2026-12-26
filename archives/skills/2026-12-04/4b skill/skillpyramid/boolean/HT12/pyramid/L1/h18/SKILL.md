---
name: HT-ht12-h18
description: |
  Evaluates conditions a-f in priority order to select hotel based on first true condition, with default applied if none are met
---

# HT-ht12-h18  

## Purpose  
Select a hotel for a business trip based on condition evaluations in priority order, using a reusable condition evaluator.

## When to Use  
- When determining a hotel for a business trip based on specific criteria.  
- When conditions (a, b, c, d, e, f) need to be evaluated in order of priority.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
1. [reuse skill: ConditionEvaluator | when: evaluate conditions a-f in priority order | provides: hotel selection based on first true condition]  
2. The evaluator returns the selected hotel according to the first true condition (a, b, c, d, e, f) in priority order.  
3. If no conditions are true, the default hotel is used.  

## Verification  
- Confirm the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- The condition evaluator handles specific rules (e.g., train arrival for condition b).  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
