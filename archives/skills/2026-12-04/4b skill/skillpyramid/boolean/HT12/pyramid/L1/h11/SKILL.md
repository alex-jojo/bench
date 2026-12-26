---
name: HT-ht12-h11
description: |
  Selects Qinglan Hotel when condition a is true by delegating to ConditionEvaluator
---

# HT-ht12-h11

## Purpose  
Selects Qinglan Hotel when condition a (meeting before 09:00 on the morning after check-in) is true, delegating to the ConditionEvaluator for comprehensive condition evaluation.

## When to Use  
- When determining a hotel based on condition a being true.  
- When the selection logic is part of a broader condition-based evaluation system.

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
[reuse skill: ConditionEvaluator | when: condition a is true | provides: hotel selection based on first true condition]  
If condition a is true, delegate to ConditionEvaluator to evaluate all conditions in priority order. The ConditionEvaluator will select Qinglan Hotel as specified for condition a.

## Verification  
- Confirm that the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
