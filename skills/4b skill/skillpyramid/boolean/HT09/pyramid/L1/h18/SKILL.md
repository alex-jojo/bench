---
name: HT-ht09-h18
description: |
  Select Hechuan Hotel when condition c (three consecutive nights) is true, with delegation to train-arrival rule when applicable.
---

# HT-ht09-h18: Hotel Selection for Three-Night Stays

## Purpose  
Select the Hechuan Hotel when the lead guest's stay meets condition c (three consecutive nights), with delegation to the train-arrival rule when applicable.

## When to Use  
- When condition **c** (three consecutive nights) is true.  
- When condition **b** (train arrival) is true and overrides condition **c**.  

## Inputs / Expected Context  
- Condition **c** (three consecutive nights) is true.  
- Condition **b** (train arrival) may also be true, requiring delegation to the train-arrival rule.  

## Workflow  
1. Check if condition **b** (train arrival) is true.  
   - If true, [reuse skill: select-hechuan-on-train-arrival | when: train arrival | provides: Hechuan Hotel selection].  
2. If condition **b** is false, check if condition **c** (three consecutive nights) is true.  
   - If true, select **Hechuan Hotel**.  
3. If neither condition **b** nor **c** is true, use the default hotel selection (not specified in this example).  

## Verification  
- Confirm condition **b** (train arrival) is true before delegating to the train-arrival rule.  
- Validate that condition **c** is true when selecting Hechuan Hotel.  

## Constraints / Guardrails  
- Only applies when condition **c** is true and not overridden by condition **b**.  
- Delegation to the train-arrival rule takes precedence if condition **b** is true.  

## Output  
**Hechuan Hotel** is selected when condition **c** is true, or when condition **b** (train arrival) is true and the train-arrival rule applies.
