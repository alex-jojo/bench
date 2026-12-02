---
name: HT-ht12-h13
description: |
  Selects hotel based on condition-based evaluation using the ConditionEvaluator skill.
---

# HT-ht12-h13  

## Purpose  
Select a hotel for a business trip when the lead guest's final intercity leg is a train, using the ConditionEvaluator to determine the correct hotel based on priority conditions.

## When to Use  
- When the lead guest arrives by train (b = true) and the hotel selection depends on condition-based evaluation.  
- When the hotel selection requires checking multiple conditions in priority order.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
1. [reuse skill: ConditionEvaluator | when: train arrival | provides: condition-based hotel selection]  
2. The ConditionEvaluator evaluates conditions a-f in priority order.  
3. If condition b (train arrival) is true, the hotel is selected based on the first true condition, with the default applied if none are met.  

## Verification  
- Confirm that the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- The ConditionEvaluator must evaluate conditions strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
