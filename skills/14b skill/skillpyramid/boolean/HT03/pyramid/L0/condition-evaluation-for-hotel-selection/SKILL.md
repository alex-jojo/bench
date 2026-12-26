---
name: condition-evaluation-for-hotel-selection
description: |
  Evaluates conditions a-f in sequence to determine the first applicable hotel selection rule, with default fallback if all conditions are false.
---

# Condition Evaluation for Hotel Selection  

## Purpose  
Determine the correct hotel by sequentially evaluating conditions a, b, c, d, e, f and selecting the first true condition's associated hotel. If no conditions are true, apply the default hotel selection.  

## When to Use  
When selecting a hotel based on the public task structure involving conditions a-f (arrival time, train travel, consecutive nights, first visit, etc.).  

## Inputs / Expected Context  
- A business trip itinerary with explicit values for conditions a-f (arrival time, train travel, consecutive nights, first visit, etc.).  
- A list of hotel options (Songting, Yunbo, Hechuan, Qinglan) mapped to specific condition rules.  

## Workflow  
1. Evaluate condition **a** (early meeting) first. If true, select the hotel mapped to **a**.  
2. If **a** is false, evaluate **b** (train travel). If true, select the hotel mapped to **b**.  
3. If **b** is false, evaluate **c** (three consecutive nights). If true, select the hotel mapped to **c**.  
4. If **c** is false, evaluate **d** (arrival after 22:00). If true, select the hotel mapped to **d**.  
5. If **d** is false, evaluate **e** (first visit). If true, select the hotel mapped to **e**.  
6. If **e** is false, evaluate **f** (group travel). If true, select the hotel mapped to **f**.  
7. If all conditions are false, apply the default hotel selection.  

## Verification  
- Confirm that conditions were evaluated in the exact order a → b → c → d → e → f.  
- Verify that the first true condition's mapped hotel was selected, or the default if all are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the specified order (a, b, c, d, e, f).  
- The default hotel is only used when all six conditions are false.  
- No condition can override a previously evaluated true condition.  

## Output  
The hotel selected based on the first true condition in the ordered evaluation sequence or the default hotel.
