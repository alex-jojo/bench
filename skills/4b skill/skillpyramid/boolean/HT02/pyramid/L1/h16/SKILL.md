---
name: HT-ht02-h16
description: |
  **Skill:**
---

**Skill:**  
If the meeting starts strictly before 09:00 on the morning after check-in (condition a is true), the hotel is determined via reuse of the Songting Hotel selection logic.  

**Observations:**  
- In the provided example (H16), condition a was true (meeting at 08:30), and the correct hotel was **Qinglan Hotel**.  
- This suggests that condition a maps to Qinglan Hotel, though this is untested in other cases.  
- Other conditions (e.g., c for three nights, d for arrival after 22:00) were also true but were not evaluated due to condition a being the first true.  

**Unresolved Alternatives:**  
- The mapping of other conditions (e.g., c, d, or the default) to hotels is unknown.  
- The example may be an outlier, and further data would be needed to confirm general rules.  

**Instance-Specific Guidance:**  
- Prioritize condition a first. If true, select Qinglan Hotel.  
- If condition a is false, evaluate condition b (train arrival), then c (three nights), and finally the default (if all are false).  

**Note:** This skill is based on a single example and may not generalize to all cases. Further observations are required to validate or refine the mapping of conditions to hotels.

# Select Hotel Based on Conditions

## Purpose
Determine the contract hotel using condition-based rules, with reuse of the Songting Hotel selection logic when condition a is true.

## When to Use
- When condition a (meeting before 09:00) is true and is the first valid condition in the evaluation sequence.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Other conditions (b, c, d, e, f) are either false or not evaluated first.

## Workflow
1. Check if condition a is true (meeting starts before 09:00).
2. [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel selection logic]
3. If a is false, evaluate condition b (train arrival), then c (three nights), and finally the default (if all are false).

## Verification
- Confirm the meeting time is strictly before 09:00 on the day after check-in.
- Ensure no higher-priority condition (b, c, d, e, f) is true and overrides a.

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence.
- Does not override other conditions if they are true and evaluated first.
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).

## Output
Contract hotel determined via condition-based rules, with Songting Hotel selected when condition a is true.
