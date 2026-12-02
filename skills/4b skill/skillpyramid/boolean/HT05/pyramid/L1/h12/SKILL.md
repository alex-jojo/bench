---
name: HT-ht05-h12
description: |
  **Skill:**
---

**Skill:**  
When the lead guest's final intercity leg is a train (condition b is true), the contract hotel is determined by the train-arrival-hechuan skill.  

**Observations:**  
- The lead guest's route is a high-speed train (b = true).  
- The first meeting is at 14:00 (a = false).  
- The trip covers one night (c = false).  
- Hotel arrival is at 20:40 (d = false).  
- The lead guest has visited the city before (e = false).  
- The party includes 3 travelers (f = true).  

**Tested Possibility:**  
[reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]  
This aligns with the correct feedback.  

**Unresolved Alternatives:**  
- If the lead guest's final leg were a flight or coach, condition b would be false, and the default (d) would apply.  
- If the trip covered three nights (c = true), the hotel would be determined by condition c instead.  

**Instance-Specific Guidance:**  
Prioritize condition b (train) when true. If all conditions are false, use the default (d).

## Purpose
Selects Hechuan Hotel when condition b (train arrival) is true, prioritizing train arrivals over other conditions.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true), regardless of other factors.

## Inputs / Expected Context
- Condition b: True (train arrival)
- Other conditions (a, c, d, e, f) may be true or false, but condition b takes precedence

## Workflow
1. Evaluate if condition b (train arrival) is true  
2. [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]  
3. If condition b is false, delegate to other conditions or default

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train)  
- Verify the selected hotel matches Hechuan Hotel in the itinerary

## Constraints / Guardrails
- Only applies when condition b is true  
- Takes precedence over other conditions (a, c, d, e, f) when applicable  
- Does not conflict with other conditions that may also be true

## Output
Hechuan Hotel (specifically for train arrivals)
