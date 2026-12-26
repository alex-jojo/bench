---
name: HT-ht11-h19
description: |
  **Skill:**
---

**Skill:**  
Determine the contract hotel based on meeting time, train arrival, and check-in timing using shared condition evaluation logic.

## Purpose  
Determine the contract hotel based on meeting time, train arrival, and check-in timing using shared condition evaluation logic.

## When to Use  
- Condition a (meeting before 09:00) is true  
- Conditions b (train arrival) and d (arrival after 22:00) are both true  
- Condition c (three+ nights) is true  
- Default condition d (arrival at or after 22:00) is true  

## Inputs / Expected Context  
- Condition a: Lead guest’s first meeting after check-in starts before 09:00.  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition c: Booking covers at least three consecutive nights.  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. Check if **a** is true.  
   - If true, select **Songting Hotel**.  
   - If false, [reuse skill: hotel-selection-based-on-condition-priority | when: a is false | provides: condition evaluation and hotel selection].  
2. The shared skill evaluates conditions in priority order (a → b → c → d) and delegates to specialized skills when applicable.  
3. If the shared skill returns a hotel selection, apply it directly.  

## Verification  
- Confirm **a** is true → Songting Hotel.  
- Confirm **b** and **d** are true → Yunbo Hotel via shared logic.  
- Confirm **c** is true → Hechuan Hotel.  
- Confirm **e** and **f** are true → Qinglan Hotel.  

## Constraints / Guardrails  
- Only applies when **a** is true, or **b** and **d** are both true.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  
- The shared skill handles all condition prioritization and delegation.  

## Output  
**Songting Hotel** (selected when a is true). **Yunbo Hotel** (selected when b and d are true via shared logic). **Hechuan Hotel** (selected when c is true). **Qinglan Hotel** (default when no conditions apply).
