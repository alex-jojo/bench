---
name: HT-ht09-h19
description: |
  Select Yunbo Hotel when the booking covers at least three consecutive nights (condition c is true), with a check for train arrival (condition b) via reuse.
---

# HT-ht09-h19: Select Yunbo Hotel on Three-Night Stay

## Purpose  
Select Yunbo Hotel when the booking meets condition c (three consecutive nights), with a fallback to Hechuan Hotel if condition b (train arrival) is true.

## When to Use  
- When condition **c** (three consecutive nights) is true.  
- When condition **b** (train arrival) is true and overrides condition **c**.  

## Inputs / Expected Context  
- Condition **c** (three consecutive nights) is true.  
- Condition **b** (train arrival) may also be true, requiring reuse of the train-specific hotel selection.  

## Workflow  
1. Check if condition **b** (train arrival) is true.  
   [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel]  
2. If condition **b** is true, delegate to the train-specific hotel selection.  
3. If condition **b** is false, check if condition **c** (three consecutive nights) is true.  
4. If condition **c** is true, select **Yunbo Hotel**.  

## Verification  
- Confirm condition **b** is false before evaluating condition **c**.  
- Validate that the reuse reference correctly delegates to the train-specific rule when applicable.  

## Constraints / Guardrails  
- Only applies when condition **c** is true and condition **b** is false.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Yunbo Hotel** is selected when condition **c** is true and condition **b** is false.
