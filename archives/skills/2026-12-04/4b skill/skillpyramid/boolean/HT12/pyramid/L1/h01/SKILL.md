---
name: HT-ht12-h01
description: |
  Selects Songting Hotel when condition a (meeting before 09:00 on the morning after check-in) is true, delegating to the ConditionEvaluator for comprehensive condition evaluation.
---

# HT-ht12-h01  

## Purpose  
Selects Songting Hotel when condition a is true, leveraging the ConditionEvaluator for full condition-based hotel selection.

## When to Use  
- When determining a hotel based on condition a (meeting before 09:00 on the morning after check-in).  
- As a specialized case within the broader condition evaluation process.

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
1. [reuse skill: ConditionEvaluator | when: condition a is true | provides: condition-based hotel selection]  
2. The ConditionEvaluator evaluates conditions a-f in priority order and selects the corresponding hotel.  
3. If condition a is true, Songting Hotel is selected as per the example.  

## Verification  
- Confirm that the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Delegation to ConditionEvaluator ensures all conditions are evaluated in sequence.  
- Specific condition rules (e.g., train arrival for condition b) are handled by lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
