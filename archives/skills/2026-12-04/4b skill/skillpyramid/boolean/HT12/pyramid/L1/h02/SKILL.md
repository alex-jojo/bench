---
name: HT-ht12-h02
description: |
  Selects hotel based on condition evaluation using the ConditionEvaluator skill
---

# HT-ht12-h02

## Purpose  
Determine the correct hotel by evaluating conditions a-f in priority order using the ConditionEvaluator skill.

## When to Use  
- When selecting a hotel for a business trip based on condition-based criteria.  
- When conditions (a, b, c, d, e, f) are evaluated in order of priority.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
[reuse skill: ConditionEvaluator | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]  
The hotel is selected by delegating to the ConditionEvaluator skill, which evaluates conditions in priority order (a → b → c → d → e → f). The first true condition determines the hotel, with the default applied if no conditions are met.

## Verification  
- Confirm the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- The ConditionEvaluator skill handles all condition logic, including train arrival (b) and arrival time (d).  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
