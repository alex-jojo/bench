---
name: HT-ht12-h15
description: |
  Select Songting Hotel when the lead guest arrives by train (condition b is true) via condition evaluation
---

# HT-ht12-h15

## Purpose  
Select Songting Hotel when the lead guest arrives by train (condition b is true) using a condition evaluation framework.

## When to Use  
- When the lead guest arrives by train (condition b is true).  
- When condition-based hotel selection is required for train arrivals.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
1. Check if condition b (train arrival) is true.  
2. [reuse skill: ConditionEvaluator | when: condition b is true | provides: hotel selection based on condition priority]  
3. The evaluator will apply the first true condition (b) and select Songting Hotel as per the priority logic.  

## Verification  
- Confirm that the hotel matches the first true condition (b) in the priority order.  
- Validate that the default is only used when no conditions are true.  

## Constraints / Guardrails  
- Condition b must be evaluated before other conditions in the priority sequence.  
- The evaluator's logic must handle all conditions (a-f) in order.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in the evaluator.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
