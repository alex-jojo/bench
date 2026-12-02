---
name: HT-ht03-h17
description: |
  Determines the contract hotel based on the first true condition (a, b, or d) and delegates to the appropriate skill when condition b (train arrival) is true.
---

# HT-ht03-h17 (Rewritten)

## Purpose  
Determine the contract hotel based on the first true condition (a, b, or d) and delegate to the appropriate skill when condition b (train arrival) is true.

## When to Use  
- Condition **a** (meeting before 09:00) is true.  
- Condition **b** (train arrival) is true.  
- Condition **d** (arrival after 22:00) is true.  

## Inputs / Expected Context  
- Lead guest's final intercity leg (a, b, or d).  
- Status of conditions **a**, **b**, **d**, **e**, **f**.  

## Workflow  
1. Evaluate condition **a** (meeting before 09:00).  
2. If **a** is true, delegate to the **train-arrival-hotel-selection** skill when **b** is also true.  
3. If **a** is false, evaluate condition **b** (train arrival).  
   - If **b** is true, reuse the **train-arrival-hotel-selection** skill.  
4. If **b** is false, evaluate condition **d** (arrival after 22:00).  
5. If none of the conditions are true, use the default (e.g., **Yunbo Hotel** or **Qinglan Hotel**).  

## Verification  
- Confirm the lead guest's final intercity leg and condition statuses.  
- Validate the selected hotel matches the feedback for train-based travel or arrival timing.  

## Constraints / Guardrails  
- Only applies when **b** is true (train route) or **d** is true (arrival after 22:00).  
- Overrides other conditions (a, c, e, f) if **b** is true.  

## Output  
**Hechuan Hotel** (selected when **b** is true) or the default hotel (e.g., **Yunbo Hotel** or **Qinglan Hotel**).  

[reuse skill: train-arrival-hotel-selection | when: b is true | provides: Hechuan Hotel]
