---
name: HT-ht09-h14
description: |
  Evaluates conditions to determine the correct hotel, incorporating reuse of the train-arrival rule.
---

# HT-ht09-h14: Hotel Selection with Train Arrival Reuse

## Purpose  
Determine the correct hotel based on evaluated conditions, with delegation to the train-arrival rule when applicable.

## When to Use  
- When conditions a, b, c, d, e, or f are true in order.  
- Specifically, delegate to `select-hechuan-on-train-arrival` when condition **b** (train arrival) is true.

## Inputs / Expected Context  
- Conditions a, b, c, d, e, f evaluated in order.  
- The lead guest's final intercity leg method (train, flight, etc.).  

## Workflow  
1. Check if the meeting starts before 09:00 (condition **a** is true).  
2. If **a** is true, proceed with the original logic (label not Yunbo).  
3. Check if the lead guest's final intercity leg is a train (condition **b** is true).  
   - [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel selection]  
4. If **b** is true, select Hechuan Hotel via the reuse reference.  
5. If **b** is false, evaluate subsequent conditions (c, d, e, f) in order.  

## Verification  
- Confirm condition **a** is true but label is not Yunbo.  
- Validate condition **b** (train arrival) triggers the reuse reference.  
- Ensure no conflicting conditions (e.g., a, d) override the train-arrival rule.  

## Constraints / Guardrails  
- Only delegates to `select-hechuan-on-train-arrival` when condition **b** is true.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
- Hechuan Hotel if condition **b** is true.  
- Resolves label conflict for condition **a** by excluding Yunbo.
