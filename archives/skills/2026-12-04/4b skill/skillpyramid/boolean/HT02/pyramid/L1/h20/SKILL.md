---
name: HT-ht02-h20
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (condition a is true), the contract hotel is **Songting Hotel**. This is confirmed by the feedback for instance H20, where the correct label was "Songting Hotel" when a was true.  

**Instance-Specific Guidance:**  
- **Condition a** (meeting before 09:00) is true in this case (08:30), triggering the selection of Songting Hotel.  
- **Condition d** (arrival at or after 22:00) is also true, but since a is evaluated first, it overrides d.  
- **Condition e** (first visit) and **f** (two travelers) are true but are not the first valid condition.  

**Unresolved Alternatives:**  
- If condition d were true first (e.g., arrival at 22:00), the hotel might differ.  
- The mapping of condition d or e to other hotels remains untested.  

**Supporting Trajectory ID:** H20.

# HT-ht02-h20

## Purpose
Select the contract hotel based on the first true condition in the evaluation sequence, with specific handling for condition a (meeting before 09:00).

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
