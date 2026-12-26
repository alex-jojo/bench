---
name: HT-ht12-h03
description: |
  **Skill:** Uses the ConditionEvaluator to determine the hotel based on the first true condition (a-f) in priority order, with default applied if none are met.
---

# HT-ht12-h03

## Purpose  
Select a hotel by delegating to the ConditionEvaluator, which evaluates conditions a-f in priority order to determine the correct hotel.

## When to Use  
- When the lead guest's final intercity leg is a train (condition b is true).  
- When the hotel selection logic is governed by a condition-based evaluation process.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
[reuse skill: ConditionEvaluator | when: condition b is true | provides: hotel selection based on first true condition]  
The skill delegates to the ConditionEvaluator when condition b (train arrival) is true, allowing the general condition-based evaluation to determine the hotel.  

## Verification  
- Confirm that the hotel selection is governed by the ConditionEvaluator's logic.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- The ConditionEvaluator must be evaluated in priority order (a → b → c → d → e → f).  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in the ConditionEvaluator.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
