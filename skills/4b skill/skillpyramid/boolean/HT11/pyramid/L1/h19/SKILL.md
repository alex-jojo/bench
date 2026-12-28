---
name: HT-ht11-h19
description: |
  Evaluates hotel selection based on priority conditions, incorporating Hechuan Hotel selection logic for specific scenarios.
---

# HT-ht11-h19 Hotel Selection Logic

## Purpose  
Determines the contract hotel based on prioritized conditions, with integration of Hechuan Hotel selection when applicable.

## When to Use  
- When the lead guest’s meeting starts strictly before 09:00 on the day after check-in (**a**).  
- When conditions **c** (three consecutive nights) or **b** (train arrival) are true.  

## Inputs / Expected Context  
- Condition a (boolean): Meeting time relative to check-in.  
- Condition b (boolean): Final intercity leg is a train.  
- Condition c (boolean): Booking covers at least three consecutive nights.  
- Other conditions (d, e, f) as defined in the task.  

## Workflow  
1. Check if condition **a** is true. If yes, select **Songting Hotel** (overrides other conditions).  
2. If **a** is false, evaluate **b** and **c**:  
   - If either **b** (train arrival) or **c** (three nights) is true, [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: (b OR c) AND NOT a | provides: Hechuan Hotel selection logic].  
   - If neither is true, proceed with default logic (e.g., Qinglan Hotel).  

## Verification  
- Confirm that **a** is true for Songting Hotel.  
- Validate that **hechuan-hotel-selection-based-on-c-or-b** is triggered when **b** or **c** is true.  
- Ensure the first true condition in the ordered evaluation is prioritized.  

## Constraints / Guardrails  
- **a** takes precedence over **b** and **c**.  
- **hechuan-hotel-selection-based-on-c-or-b** only applies when **a** is false.  
- Assumes the first true condition in the ordered evaluation is correctly identified.  

## Output  
The contract hotel is **Songting Hotel** if condition **a** is true; otherwise, **Hechuan Hotel** if **b** or **c** is true.
