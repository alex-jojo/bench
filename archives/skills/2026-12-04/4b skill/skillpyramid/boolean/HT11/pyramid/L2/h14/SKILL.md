---
name: HT-ht11-h14
description: |
  **Skill:**
---

**Skill:**  
When a meeting starts strictly before 09:00 on the morning after check-in (condition **a** is true), the required hotel is **Hechuan Hotel**. This applies when the lead guest is visiting for the first time (e is true), the booking covers three nights (c is true), and the trip includes at least two travelers (f is true).  

# Train Arrival and Late Check-In Hotel Selection  

## Purpose  
Determine the contract hotel when the lead guest arrives by train and the arrival time is after 22:00.  

## When to Use  
- Condition **a** (meeting before 09:00) is true  
- Condition **e** (first visit) is true  
- Condition **c** (three nights) is true  
- Condition **f** (at least two travelers) is true  
- If conditions **b** (train arrival) and **d** (arrival after 22:00) are both true, delegate to [reuse skill: train-arrival-late-check-in | when: b and d | provides: Yunbo Hotel selection]

## Inputs / Expected Context  
- Condition **a**: Meeting starts strictly before 09:00 on the morning after check-in.  
- Condition **e**: Lead guest’s first visit to the destination.  
- Condition **c**: Booking covers at least three consecutive nights.  
- Condition **f**: At least two people on the trip.  
- Condition **b**: Lead guest arrives by train (high-speed or conventional).  
- Condition **d**: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: a, e, c, f | provides: conditional hotel selection]  
2. If the shared skill selects **Hechuan Hotel** under conditions **a**, **e**, **c**, and **f**, confirm it meets the task’s hidden logic.  
3. If conditions **b** and **d** are both true, delegate to [reuse skill: train-arrival-late-check-in | when: b and d | provides: Yunbo Hotel selection].  
4. If none of the above, apply default hotel selection logic.  

## Verification  
- Confirm conditions **a**, **e**, **c**, and **f** are met.  
- Ensure the selected hotel matches the task’s hidden logic (Hechuan Hotel unless conditions **b** and **d** are true).  

## Constraints / Guardrails  
- Only applies when conditions **a**, **e**, **c**, and **f** are true.  
- Overrides other conditions (b, d) only if they are true and not the first true condition.  
- Delegates to [reuse skill: train-arrival-late-check-in | when: b and d | provides: Yunbo Hotel selection] when applicable.  

## Output  
**Hechuan Hotel** (selected when a, e, c, f are true and b/d are false). **Yunbo Hotel** (selected when b and d are true).
