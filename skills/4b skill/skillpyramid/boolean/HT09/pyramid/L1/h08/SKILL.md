---
name: HT-ht09-h08
description: |
  When condition c (three consecutive nights) is true, the hotel is not Yunbo. If condition b (train arrival) is true, reuse Hechuan Hotel selection logic.
---

# HT-HT09-H08: Hotel Selection for Three-Night Stay

## Purpose  
Determine the hotel when condition c (three consecutive nights) is true, prioritizing Hechuan Hotel if condition b (train arrival) is also true.

## When to Use  
- When condition **c** (three consecutive nights) is true.  
- When condition **b** (train arrival) is true, override other rules.  

## Inputs / Expected Context  
- Condition **c** (three consecutive nights) is true.  
- Condition **b** (train arrival) may also be true.  

## Workflow  
1. Check if condition **b** (train arrival) is true.  
   [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel selection]  
2. If condition **b** is true, delegate to the Hechuan Hotel rule.  
3. If condition **b** is false, proceed with the default logic for condition **c** (three consecutive nights), ensuring the hotel is not Yunbo.  

## Verification  
- Confirm condition **b** is true before delegating to Hechuan Hotel.  
- Validate that condition **c** overrides other rules when true.  

## Constraints / Guardrails  
- Only applies when condition **c** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Hechuan Hotel** is selected if condition **b** is true. Otherwise, the hotel is determined by the default logic for condition **c** (not Yunbo).
