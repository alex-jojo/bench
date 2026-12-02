---
name: HT-ht02-h19
description: |
  **Skill:**
---

**Skill:**  
If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the hotel is **Songting Hotel**. This is supported by the example where the meeting at 08:30 (before 09:00) led to the correct selection of Songting Hotel.  

**Unresolved Alternatives:**  
- If condition **c** (three consecutive nights) is true, the hotel could be **Hechuan Hotel** (but this is untested in the example).  
- If condition **d** (arrival at or after 22:00) is true, the hotel could be **Yunbo Hotel** (but this is untested in the example).  
- The default (no conditions met) would map to **Songting Hotel**, but this is not applicable in the example.  

**Guidance:**  
Prioritize **condition a** first. If true, select **Songting Hotel**. If **a** is false, evaluate **c** and **d** in order. If none are true, default to **Songting Hotel**.  

**Example:**  
In the given case, **a** is true (meeting at 08:30), so **Songting Hotel** is selected.

# HT-ht02-h19

## Purpose
Determine the contract hotel as Songting Hotel when the first true condition is a (meeting before 09:00).

## When to Use
- When condition a (meeting before 09:00) is true and is the first valid condition in the evaluation sequence.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Other conditions (b, c, d, e, f) are either false or not evaluated first.

## Workflow
1. Check if condition a is true (meeting starts before 09:00).
2. [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel]
3. If a is false, delegate to other conditions or the default.

## Verification
- Confirm the meeting time is strictly before 09:00 on the day after check-in.
- Ensure no higher-priority condition (b, c, d, e, f) is true and overrides a.

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence.
- Does not override other conditions if they are true and evaluated first.
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).

## Output
Songting Hotel
