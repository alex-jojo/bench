---
name: HT-ht09-h10
description: |
  **Skill:**
---

**Skill:**  
When the lead guest's first meeting starts before 09:00 on the day after check-in (condition a is true), the hotel is determined by the lead guest's first visit (e is true) and the arrival time (d is false). This scenario excludes Songting Hotel, as the correct choice is influenced by the first visit and arrival timing.  

**Observations:**  
- **Condition a** is true (meeting at 08:30).  
- **Condition e** is true (first visit).  
- **Condition d** is false (arrival at 20:30, before 22:00).  
- **Condition f** is false (lead guest alone).  

**Unresolved Alternatives:**  
- The mapping between condition a and the hotel selection is ambiguous without explicit rules.  
- The correct hotel could be **Hechuan Hotel** or **Qinglan Hotel**, depending on untested criteria (e.g., arrival timing or first-visit preferences).  

**Instance-Specific Guidance:**  
Prioritize hotels that align with the first visit (e) and arrival timing (d). Avoid Songting Hotel in this scenario.  
**Answer:** Hechuan Hotel (hypothetical, based on untested logic).

# HT-ht09-h10

## Purpose  
Determine the hotel based on the lead guest's first meeting timing, first visit, and arrival time, with a reuse reference for train arrivals.

## When to Use  
- When condition **a** (meeting before 09:00 on check-in day +1) is true.  
- When condition **e** (first visit) is true and **d** (arrival time) is false.  
- When condition **b** (train arrival) is true, delegate to the dedicated rule.

## Inputs / Expected Context  
- Condition **a**, **e**, **d**, and **f** as per the task rules.  
- Condition **b** (train arrival) may trigger a reuse reference.

## Workflow  
1. Check if condition **b** is true (train arrival). If true, [reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel].  
2. If condition **a** is true (meeting before 09:00), proceed to evaluate **e** (first visit) and **d** (arrival time).  
3. If **e** is true and **d** is false (arrival before 22:00), select Hechuan Hotel.  
4. If **f** is false (only lead guest), avoid Songting Hotel.  

## Verification  
- Confirm the lead guest's arrival method (train vs. other) to trigger the reuse reference.  
- Validate that conditions **a**, **e**, and **d** align with the selected hotel.  

## Constraints / Guardrails  
- Only applies when condition **a** is true and **e** is true with **d** false.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Hechuan Hotel** is selected when conditions a, e, and d align, or when condition b (train arrival) is true.
