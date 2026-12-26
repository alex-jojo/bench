---
name: HT-ht11-h15
description: |
  **Skill:** When condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the required hotel is **Hechuan Hotel**. If condition **a** is false, evaluate conditions **b** (train arrival) and **d** (arrival after 22:00) using the hotel-selection-based-on-condition-priority skill.
---

# HT-ht11-h15: Hotel Selection Based on Meeting Time and Train Arrival

## Purpose  
Determine the contract hotel when the meeting starts strictly before 09:00 on the morning after check-in. Evaluate other conditions using the hotel-selection-based-on-condition-priority skill when necessary.

## When to Use  
- Condition **a** (meeting before 09:00) is true  
- Or, if condition **a** is false, and conditions **b** (train arrival) and **d** (arrival after 22:00) are true  

## Inputs / Expected Context  
- Condition **a**: Meeting starts strictly before 09:00 on the morning after check-in.  
- Condition **b**: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition **d**: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. Verify condition **a** is true.  
   - If true, select **Hechuan Hotel**.  
2. If condition **a** is false:  
   - Check if conditions **b** (train arrival) and **d** (arrival after 22:00) are true.  
   - If both are true, reuse the [hotel-selection-based-on-condition-priority] skill to select the hotel.  
   - If not, evaluate other conditions (e.g., **c**, **e**, **f**) as per standard logic.  

## Verification  
- Confirm condition **a** is true for **Hechuan Hotel**.  
- Validate that [hotel-selection-based-on-condition-priority] is used when **b** and **d** are true, resulting in **Yunbo Hotel**.  

## Constraints / Guardrails  
- Prioritizes condition **a** as the first check.  
- Only reuses [hotel-selection-based-on-condition-priority] when **b** and **d** are true.  
- Overrides other conditions (e.g., **c**, **e**, **f**) only if they are not the first true condition.  

## Output  
**Hechuan Hotel** (when condition **a** is true) or result from [hotel-selection-based-on-condition-priority] (when **b** and **d** are true).
