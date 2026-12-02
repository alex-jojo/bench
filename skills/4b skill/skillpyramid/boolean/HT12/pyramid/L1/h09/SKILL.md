---
name: HT-ht12-h09
description: |
  Selects Hechuan Hotel when the lead guest's first meeting after check-in starts strictly before 09:00, using condition evaluation logic
---

# HT-ht12-h09

## Purpose  
Select Hechuan Hotel when the lead guest's first meeting after check-in starts before 09:00, leveraging condition evaluation logic.

## When to Use  
- When determining hotel selection based on meeting timing relative to check-in.  
- When condition a (meeting before 09:00) is true.  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
[reuse skill: ConditionEvaluator | when: a is true | provides: hotel selection based on first true condition]  
If condition a is true (meeting starts before 09:00), delegate to ConditionEvaluator to determine hotel selection.  

## Verification  
- Confirm hotel matches the first true condition (a) in priority order.  
- Validate that ConditionEvaluator correctly applies condition a logic.  

## Constraints / Guardrails  
- Delegates to ConditionEvaluator only when condition a is true.  
- Maintains priority order of condition evaluation.  
- Does not override ConditionEvaluator's logic for other conditions.  

## Output  
Hechuan Hotel when condition a is true, or default hotel if no conditions are met.
