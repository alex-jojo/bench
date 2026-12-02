---
name: HT-ht12-h12
description: |
  Select Songting Hotel when condition a (meeting before 09:00 on the morning after check-in) is true, using the ConditionEvaluator for condition evaluation
---

# HT-ht12-h12  

## Purpose  
Select the Songting Hotel when condition a is true by delegating to the ConditionEvaluator for condition evaluation.

## When to Use  
- When determining the hotel based on condition a (meeting before 09:00 on the morning after check-in).  
- When leveraging the ConditionEvaluator for condition-based hotel selection.

## Inputs / Expected Context  
- Condition a: Boolean value indicating if the meeting starts before 09:00 on the morning after check-in.  
- ConditionEvaluator: The shared skill for evaluating conditions in priority order.

## Workflow  
1. Evaluate condition a using the ConditionEvaluator.  
2. [reuse skill: ConditionEvaluator | when: condition a is true | provides: evaluation of condition a]  
3. If condition a is true, select the Songting Hotel.  
4. If condition a is false, proceed to evaluate subsequent conditions as per the ConditionEvaluator's logic.

## Verification  
- Confirm that condition a is evaluated correctly using the ConditionEvaluator.  
- Validate that the Songting Hotel is selected only when condition a is true.

## Constraints / Guardrails  
- Delegation to ConditionEvaluator must occur strictly when condition a is true.  
- The ConditionEvaluator's priority order must be preserved for accurate hotel selection.  
- Specific condition mappings (e.g., train arrival for condition b) are handled by lower-level skills.

## Output  
The Songting Hotel when condition a is true, or the hotel selected via ConditionEvaluator's logic if condition a is false.
