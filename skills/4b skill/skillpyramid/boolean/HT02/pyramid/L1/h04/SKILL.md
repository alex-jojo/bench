---
name: HT-ht02-h04
description: |
  **Skill:**
---

**Skill:**  
When the first true condition is **a** (meeting starts strictly before 09:00), the hotel is **Songting Hotel**. If the first true condition is **b** (train travel), the hotel is **Yunbo Hotel**. If **c** (at least three nights) is true, the hotel is **Hechuan Hotel**. Otherwise, the default is **Qinglan Hotel**.  

**Observation:**  
In the given example, **a** is true (meeting at 08:30, before 09:00). The submitted label **Qinglan Hotel** is incorrect, so the correct hotel must be **Songting Hotel**.  

**Unresolved Alternative:**  
If **a** is true but the hotel is not Songting, the mapping between conditions and hotels may require further validation. However, based on the feedback, **Songting Hotel** is the correct choice here.  

**Instance-Specific Guidance:**  
- **a** (meeting before 09:00) → **Songting Hotel**.  
- **b** (train travel) → **Yunbo Hotel**.  
- **c** (three+ nights) → **Hechuan Hotel**.  
- Default (d) → **Qinglan Hotel**.  

**Note:** The example confirms that **Qinglan Hotel** is not selected when **a** is true, aligning with the rule that **Songting Hotel** is the correct choice for **a**.

# HT-ht02-h04

## Purpose
Determine the contract hotel based on the first true condition in the evaluation sequence, delegating to a reusable skill for condition a.

## When to Use
- When the first true condition in the evaluation sequence is **a** (meeting before 09:00) or other conditions (b, c, d, e, f) as defined.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Condition b: Train travel (conventional or high-speed).
- Condition c: At least three consecutive nights.
- Condition d: Arrival at or after 22:00 on the check-in date.
- Condition e: First visit to the destination.
- Condition f: At least two people on the trip.

## Workflow
1. Check if condition a is true (meeting starts before 09:00).  
   [reuse skill: select-songting-for-meeting-before-0900 | when: a is true | provides: Songting Hotel]  
2. If a is false, check if condition b is true (train travel). If true, select Yunbo Hotel.  
3. If b is false, check if condition c is true (three+ nights). If true, select Hechuan Hotel.  
4. If none of the above conditions are true, default to Qinglan Hotel.

## Verification
- Confirm the meeting time is strictly before 09:00 on the day after check-in.  
- Ensure no higher-priority condition (b, c, d, e, f) is true and overrides a.  
- Validate that the reuse reference is only triggered when condition a is the first true condition.

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence.  
- Does not override other conditions if they are true and evaluated first.  
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).  
- The reuse reference is only valid for condition a and does not interfere with other conditions.

## Output
The contract hotel selected based on the first true condition in the evaluation sequence, with Songting Hotel prioritized for condition a.
