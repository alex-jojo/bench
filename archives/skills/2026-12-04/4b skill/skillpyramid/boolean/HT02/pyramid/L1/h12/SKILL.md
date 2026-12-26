---
name: HT-ht02-h12
description: |
  Select Songting Hotel based on condition a (meeting before 09:00) being the first valid condition
---

# HT-ht02-h12: Hotel Selection for Meeting Before 09:00

## Purpose
Determine the contract hotel as Songting Hotel when condition a (meeting before 09:00) is true and is the first valid condition in the evaluation sequence.

## When to Use
- When condition a (meeting before 09:00) is true and is the first valid condition in the evaluation sequence.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Other conditions (b, c, d, e, f) are either false or not evaluated first.

## Workflow
1. Check if condition a is true (meeting starts before 09:00).
2. [reuse skill: select-songting-for-meeting-before-0900 | when: a is true and first valid condition | provides: Songting Hotel selection]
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
