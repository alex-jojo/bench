---
name: HT-ht09-h13
description: |
  Determine the correct hotel based on the first true condition (a, b, c) or default, with reuse of train-arrival-specific logic.
---

# Hotel Selection Logic

## Purpose  
Determine the correct hotel based on the first true condition (a, b, c) or default, with reuse of train-arrival-specific logic.

## When to Use  
- When evaluating hotel selection based on trip conditions.  
- Specifically, when condition **b** (train arrival) is true, delegate to the train-arrival rule.

## Inputs / Expected Context  
- Conditions a, b, c, d, e, f.  
- The lead guest's travel method and arrival details.

## Workflow  
1. Check if condition **a** (meeting before 09:00) is true.  
2. If **a** is true, select the hotel based on the first true condition (not Yunbo, as confirmed by example).  
3. If **a** is false, check if condition **b** (train arrival) is true.  
   [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel selection]  
4. If **b** is true, delegate to the train-arrival rule.  
5. If **b** is false, check condition **c** (minimum 3 nights).  
6. If **c** is true, proceed with the hotel selection.  
7. If none of the conditions are true, use the default (d or e/f).

## Verification  
- Confirm condition **a** is evaluated first.  
- Validate that the reuse reference for **b** is triggered only when train arrival is confirmed.  
- Ensure the train-arrival rule overrides other conditions when applicable.

## Constraints / Guardrails  
- Only delegates to train-arrival rule when condition **b** is explicitly true.  
- Overrides other rules if condition **b** is evaluated first.  
- Does not conflict with condition **d** (arrival time) or **e** (first visit) when applicable.

## Output  
The correct hotel based on the first true condition (a, b, c) or default, with Hechuan Hotel selected when condition **b** (train arrival) is true.
