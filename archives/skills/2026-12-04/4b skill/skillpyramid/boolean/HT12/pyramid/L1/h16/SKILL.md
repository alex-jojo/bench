---
name: HT-ht12-h16
description: |
  Selects hotel based on condition evaluation using a shared reusable logic
---

# HT-ht12-h16  

## Purpose  
Select a hotel for a business trip based on condition evaluation using a shared reusable logic.

## When to Use  
- When determining a hotel for a business trip based on specific criteria.  
- When conditions (a, b, c, d, e, f) are evaluated in order of priority.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
[reuse skill: ConditionEvaluator | when: conditions a-f evaluated | provides: hotel selection based on first true condition]  
Use the result of the condition evaluation to select the corresponding hotel. If no conditions are true, use the default hotel.

## Verification  
- Confirm the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when no conditions are true.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
