---
name: HT-ht03-h11
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg is a train (not flight, bus, or car), and the hotel arrival is at or after 22:00 on the check-in date, then the contract hotel is **Yunbo Hotel**.  

**Observations:**  
- The lead guest flew into the city (flight), so **b = false**.  
- The hotel arrival is at 22:30 (after 22:00), so **d = true**.  
- The trip has two travelers (**f = true**).  
- The first meeting is at 09:30 (after 09:00), so **a = false**.  
- The stay is two nights (**c = false**).  
- The lead guest has visited the city before (**e = false**).  

**Analysis:**  
The first true condition is **d** (arrival at 22:30). However, the correct label is **Yunbo Hotel**, which suggests that the mapping of conditions to hotels is not directly tied to **d**. Instead, the presence of **f** (two travelers) and **d** (arrival after 22:00) might override the default logic. The example indicates that **Yunbo Hotel** is selected when **d** is true, even though **d** is the default condition. This implies that **d** maps to **Yunbo Hotel** in this specific case.  

**Instance-Specific Guidance:**  
- If the arrival is after 22:00 and the trip has two travelers, prioritize **Yunbo Hotel**.  
- Ensure that **d** is evaluated first, but the final decision may depend on **f** in cases where **d** is true.

## Purpose  
Select the contract hotel based on the lead guest's intercity leg and arrival conditions, with delegation to a specialized train arrival skill when applicable.

## When to Use  
- The lead guest's final intercity leg is a train (condition b is true).  
- Or, when condition d (arrival after 22:00) is true and the trip has two travelers (condition f is true).  

## Inputs / Expected Context  
- Lead guest's final intercity leg type (train, flight, bus, or car).  
- Hotel arrival time and date.  
- Trip traveler count.  

## Workflow  
1. Evaluate condition **b** (train route).  
   - If **b** is true:  
     [reuse skill: train-arrival-hotel-selection | when: train route | provides: Hechuan Hotel]  
2. If **b** is false:  
   - Evaluate condition **d** (arrival after 22:00).  
     - If **d** is true and **f** (two travelers) is true:  
       Select **Yunbo Hotel**.  
     - Else: Use default logic (e.g., based on other conditions).  

## Verification  
- Confirm the lead guest's final intercity leg type.  
- Validate the selected hotel matches the feedback for the specific conditions.  

## Constraints / Guardrails  
- Only applies when **b** is true (train route) or **d** is true with **f** (two travelers).  
- Overrides other conditions (a, c, d, e, f) if **b** is true.  

## Output  
**Yunbo Hotel** (when **d** is true and **f** is true) or **Hechuan Hotel** (when **b** is true).
