---
name: HT-ht11-h07
description: |
  **Skill:**
---

**Skill:**  
When the hotel arrival is at or after 22:00 on the check-in date (condition d is true), the lead guest has not visited the city before (e is false), and the trip involves two travelers (f is true), the **Yunbo Hotel** is selected.  

**Explanation:**  
In the example, the lead guest flies into the city (b is false), the stay is two nights (c is false), and the meeting starts at 09:30 (a is false). All three conditions (a, b, c) are false, so the default (d) is used. Since the hotel arrival is at 22:30 (after 22:00), **d is true**, and the correct hotel is **Yunbo Hotel**.  

**Unresolved Alternatives:**  
- If the default (d) is true but the lead guest has visited the city before (e is true), the hotel selection might differ.  
- The mapping of conditions to hotels is not explicitly defined in the task, so other conditions (e.g., a, b, c) could also influence the choice in different scenarios.  

**Instance-Specific Guidance:**  
Prioritize condition d when the hotel arrival is at or after 22:00, and the trip involves two travelers with no prior visit to the city.

# Hechuan Hotel Selection Based on Condition c or b  

## Purpose  
Selects the Hechuan Hotel when the booking meets either condition c (three consecutive nights) or condition b (train arrival).  

## When to Use  
- Condition c (booking covers at least three consecutive nights) is true.  
- Condition b (lead guest's final intercity leg is a train) is true.  

## Inputs / Expected Context  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  

## Workflow  
1. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: c or b | provides: Hechuan Hotel selection]  
2. If the shared skill's conditions are not met, check if condition d is true, e is false, and f is true. If so, select Yunbo Hotel.  
3. If neither condition is met, use the default hotel selection rules.  

## Verification  
- Confirm that either condition c or condition b is true.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition c or condition b is true.  
- Does not override other conditions (e.g., condition a, d, e, f) if they are also true.  
- Assumes the first true condition in the ordered evaluation is c or b.  

## Output  
The contract hotel is **Yunbo Hotel**.
