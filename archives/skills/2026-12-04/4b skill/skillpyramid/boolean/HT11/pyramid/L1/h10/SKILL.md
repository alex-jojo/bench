---
name: HT-ht11-h10
description: |
  **Skill:** When condition **c** (three consecutive nights) is true, the hotel is **Hechuan Hotel**, unless condition **b** (train arrival) and **d** (arrival after 22:00) are both true, in which case the train-arrival-late-check-in skill is used.
---

# HT-ht11-h10: Hotel Selection for Three-Night Stays

## Purpose  
Determine the contract hotel when the lead guest's stay meets condition c (three consecutive nights), unless condition b (train arrival) and d (arrival after 22:00) are both true, in which case the train-arrival-late-check-in skill is used.

## When to Use  
- Condition c (three consecutive nights) is true  
- Condition b (train arrival) and d (arrival after 22:00) are both true, overriding condition c  

## Inputs / Expected Context  
- Condition c: The booking covers at least three consecutive nights.  
- Condition b: The lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: a, b, c, d | provides: Hotel selection based on condition priority]  
   - The shared logic evaluates conditions in order (a → b → c → d) and delegates to specialized skills when applicable.  
2. If the shared skill determines the hotel is **Hechuan Hotel** (via condition c), select it.  
3. If the shared skill determines the hotel is **Yunbo Hotel** (via condition b and d), select it.  

## Verification  
- Confirm the shared skill evaluates conditions in order (a → b → c → d).  
- Ensure the train-arrival-late-check-in skill is used only when conditions b and d are both true.  
- Validate that the selected hotel matches the task’s hidden logic (Hechuan Hotel when c is true, Yunbo Hotel when b and d are true).  

## Constraints / Guardrails  
- Only applies when condition c is true and condition b/d are false.  
- Overrides condition c if condition b and d are both true.  
- Does not interfere with other conditions (a, e, f) as they are evaluated first.  

## Output  
**Hechuan Hotel** (selected when condition c is true and condition b/d are false)  
**Yunbo Hotel** (selected when condition b and d are both true via reuse of train-arrival-late-check-in)
