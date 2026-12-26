---
name: HT-ht12-h14
description: |
  Selects a hotel based on condition evaluation using the ConditionEvaluator skill
---

# HT-ht12-h14

## Purpose  
Select a hotel for a business trip based on condition evaluation, delegating to the ConditionEvaluator skill for logic.

## When to Use  
- When determining a hotel for a business trip based on specific criteria.  
- When conditions (a, b, c, d, e, f) are evaluated in order of priority.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true (Qinglan Hotel).  

## Workflow  
[reuse skill: ConditionEvaluator | when: conditions a-f | provides: hotel selection based on first true condition]  
Evaluate conditions a-f in priority order. If any condition is true, the corresponding hotel is selected. If all conditions are false, the default hotel (Qinglan Hotel) is used.

## Verification  
- Confirm the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel (Qinglan Hotel) if no conditions are met.
