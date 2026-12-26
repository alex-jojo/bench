---
name: HT-ht12-h17
description: |
  Selects hotel based on condition evaluation using a reusable condition-based hotel selection mechanism
---

# HT-ht12-h17

## Purpose  
Delegate hotel selection to a condition-based evaluator that prioritizes criteria for business trips.

## When to Use  
- When determining a hotel for a business trip based on specific criteria.  
- When conditions (a, b, c, d, e, f) need to be evaluated in priority order.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
1. [reuse skill: ConditionEvaluator | when: condition evaluation | provides: hotel selection based on first true condition]  
2. The evaluator sequentially checks conditions a-f in priority order.  
3. The first true condition determines the hotel, with the default applied if no conditions are met.  

## Verification  
- Confirm the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- The reusable evaluator handles specific condition rules (e.g., train arrival for condition b).  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
