---
name: HT-ht09-h17
description: |
  **Skill:**
---

**Skill:**  
If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the required hotel is **Yunbo Hotel**. This is confirmed by the feedback for instance H17, where the meeting at 08:59 triggered condition **a**, leading to the correct selection of Yunbo Hotel.  

**Instance-Specific Guidance:**  
- **Condition a** is true when the meeting time is before 09:00 on the day after check-in.  
- **Condition b** (train arrival) is false here (coach arrival), so it is not applicable.  
- **Condition d** (arrival at or after 22:00) is false (arrival at 21:59), so it is not triggered.  
- **Condition c** (three consecutive nights) and **e** (first visit) are true but do not override condition **a**.  

**Unresolved Alternative:**  
If condition **a** is false, the hotel selection depends on other conditions (e.g., train arrival, late arrival, or default). However, in this case, **a** is the first true condition, and the feedback confirms Yunbo Hotel as correct.

# HT-ht09-h17 Rewritten

## Purpose  
Select the hotel based on the first applicable condition, with a reuse reference for train arrival scenarios.

## When to Use  
- When condition **a** is true (meeting before 09:00 on the day after check-in).  
- When condition **b** (train arrival) is true, delegate to the specialized skill.  
- When no other conditions override the default.

## Inputs / Expected Context  
- Condition **a**, **b**, **c**, **d**, **e**, **f** as defined in the task rules.  
- The lead guest's final intercity leg method (train, coach, etc.).

## Workflow  
1. Check if condition **b** (train arrival) is true. If true, reuse [reuse skill: select-hechuan-on-train-arrival | when: train arrival | provides: Hechuan Hotel selection].  
2. If condition **b** is false, check if condition **a** is true. If true, select **Yunbo Hotel**.  
3. If condition **a** is false, evaluate other conditions (c, d, e, f) in order.  
4. If no conditions apply, use the default hotel selection logic.

## Verification  
- Confirm the lead guest's arrival method matches the train criteria for condition **b**.  
- Validate that no other conditions (e.g., a, d) conflict with the reuse reference.  

## Constraints / Guardrails  
- Only applies when condition **b** is true for the reuse reference.  
- Overrides other rules if condition **b** is evaluated first.  

## Output  
**Yunbo Hotel** is selected when condition **a** is true. **Hechuan Hotel** is selected when condition **b** is true and the reuse reference is applied.
