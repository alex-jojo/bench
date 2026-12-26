---
name: HT-ht02-h14
description: |
  Select Hechuan Hotel when the lead guest's final intercity leg is a train (condition b is true), with a check for condition a (meeting before 09:00) via reuse.
---

# HT-ht02-h14: Train Arrival Hotel Selection

## Purpose
Determine the contract hotel as Hechuan Hotel when the lead guest arrives by train, with a check for condition a (meeting before 09:00) via reuse.

## When to Use
- When condition b (train arrival) is true and is the first valid condition in the evaluation sequence.
- If condition a is true and evaluated first, delegate to `select-songting-for-meeting-before-0900`.

## Inputs / Expected Context
- Condition b: Lead guest's final intercity leg is a train (true).
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in (may be true or false).
- Other conditions (c, d, e, f) are either false or not evaluated first.

## Workflow
1. Check if condition a is true (meeting before 09:00).
   - If true, [reuse skill: select-songting-for-meeting-before-0900 | when: a is true | provides: Songting Hotel selection].
   - If false, proceed to check condition b.
2. If condition b is true, select Hechuan Hotel as the contract hotel.
3. If no conditions are true, delegate to default (unspecified).

## Verification
- Confirm condition b is true and is the first valid condition.
- Ensure condition a is checked first and overrides if true.
- Validate that Hechuan Hotel is selected only when condition b is the first true condition.

## Constraints / Guardrails
- Only applies when condition b is true and is the first valid condition.
- Does not override condition a if it is true and evaluated first.
- Assumes condition a is checked before condition b in the evaluation sequence.

## Output
Hechuan Hotel (when condition b is true and not overridden by condition a)
