---
name: HT-ht02-h08
description: |
  **Skill:** Determine the contract hotel using the default logic when conditions a, b, and c are false, with a check for condition a's priority.
---

# HT-ht02-h08: Hotel Selection Default Logic

## Purpose
Determine the contract hotel using the default logic when conditions a, b, and c are false, with a check for condition a's priority.

## When to Use
- When conditions a, b, and c are all false, and the default logic applies.
- Specifically, if condition a is true and is the first valid condition, delegate to the specialized skill for meeting-based hotel selection.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Conditions b, c, d, e, f: As defined in the task rules.
- Prior context of lead guest's visit history (e) and group size (f).

## Workflow
1. Check if condition a is true (meeting before 09:00).  
   [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel selection]  
2. If a is false, evaluate conditions b, c, d, e, f in order.  
3. If all three conditions (a, b, c) are false, apply the default logic based on e and f.  
   - If e is false and f is true, select a hotel aligned with prior visits and group size.  

## Verification
- Confirm condition a's validity before delegating to the specialized skill.  
- Ensure the default logic is applied only when a, b, and c are all false.  
- Validate that the reuse reference correctly triggers when condition a is true.  

## Constraints / Guardrails
- Only delegates to `select-songting-for-meeting-before-0900` when condition a is true and is the first valid condition.  
- Does not override other conditions if they are true and evaluated first.  
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).  

## Output
- Songting Hotel (when condition a is true and first valid).  
- Default hotel (based on e and f) when conditions a, b, c are false.
