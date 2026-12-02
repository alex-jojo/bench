---
name: HT-ht12-h05
description: |
  Selects the default hotel ("Qinglan Hotel") when all conditions evaluate to false, delegating condition evaluation to the shared ConditionEvaluator skill.
---

# HT-ht12-h05

## Purpose  
Select the default hotel when all conditions are false, leveraging the shared condition evaluation logic.

## When to Use  
- When no specific conditions (a-f) are met, and the default hotel is required.  
- When the scenario matches the criteria for the default option.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: "Qinglan Hotel" (fallback option).  

## Workflow  
1. [reuse skill: ConditionEvaluator | when: conditions a-f | provides: hotel selection]  
2. If all conditions evaluate to false, the default hotel ("Qinglan Hotel") is selected.  

## Verification  
- Confirm the hotel matches the default when no conditions are true.  
- Validate that the ConditionEvaluator correctly delegates to the shared logic.  

## Constraints / Guardrails  
- Conditions must be evaluated in priority order (a → b → c → d → e → f).  
- The default hotel is only applicable when all conditions are false.  
- Delegation to ConditionEvaluator preserves the shared condition evaluation pattern.  

## Output  
"Qinglan Hotel" when all conditions (a-f) are false, otherwise the result of ConditionEvaluator.
