---
name: HT-ht03-h10
description: |
  **Skill:**
---

**Skill:**  
When the lead guest arrives by train (condition b is true) and the trip includes at least three consecutive nights (condition c is true), the hotel is **Hechuan Hotel** via the shared train arrival logic.

**Evidence:**  
- The lead guest arrives by train (b = true).  
- The trip spans 5 nights (c = true).  
- The first meeting is at 09:10 (a = false).  
- Arrival time is 23:10 (d = true, but b takes precedence).  
- The lead guest is alone (f = false).  

**Unresolved Alternatives:**  
- If the arrival method were a flight or coach (b = false), the hotel selection would depend on condition d (arrival time ≥ 22:00) or condition c (3+ nights).  
- The choice of Hechuan Hotel under condition b is confirmed by feedback, but no explicit rule links train arrivals to this specific hotel.  

**Guidance:**  
Prioritize condition b (train arrival) over others. If b is true, delegate to the shared train arrival logic. For other arrival methods, evaluate conditions c, d, e, and f as per original logic.

# HT-ht03-h10 Rewritten

## Purpose  
Selects the contract hotel based on the lead guest's arrival method and trip duration, delegating to the shared train arrival logic when applicable.

## When to Use  
- Condition **b** (train route) is true.  
- If **b** is false, evaluate conditions **c**, **d**, **e**, and **f** as per original logic.

## Inputs / Expected Context  
- Lead guest's final intercity leg (train, flight, coach, or car).  
- Trip duration (at least three consecutive nights).  
- Arrival time and other contextual factors.

## Workflow  
1. Evaluate condition **b** (train route).  
2. If **b** is true, delegate to [reuse skill: train-arrival-hotel-selection | when: condition b is true | provides: Hechuan Hotel].  
3. If **b** is false, evaluate conditions **c**, **d**, **e**, and **f** in order.  
4. Select the first true condition or default to the correct hotel based on feedback.

## Verification  
- Confirm the lead guest's final intercity leg is a train (for train-based delegation).  
- Validate the selected hotel matches the feedback for train-based travel.  

## Constraints / Guardrails  
- Only applies when **b** is true (train route).  
- Overrides other conditions (a, c, d, e, f) if **b** is true.  
- For non-train arrivals, follow original logic for conditions c, d, e, f.  

## Output  
**Hechuan Hotel** (selected when the lead guest's final intercity leg is a train).  
**Songting Hotel** (selected when conditions c, d, e, f are met and **b** is false).
