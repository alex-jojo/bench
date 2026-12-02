---
name: HT-ht02-h01
description: |
  **Skill:** When condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the hotel is **Songting Hotel** via reuse. This is confirmed by the example where **a** was true and the correct label was **Songting Hotel**.
---

# HT-ht02-h01: Hotel Selection for Meeting Before 09:00

## Purpose
Determine the contract hotel as Songting Hotel when condition a is true, using a delegated reusable capability.

## When to Use
- When condition a (meeting before 09:00) is true and is the first valid condition in the evaluation sequence.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Other conditions (b, c, d, e, f) are either false or not evaluated first.

## Workflow
1. Check if condition a is true (meeting starts before 09:00).
2. [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel selection]
3. If a is false, evaluate subsequent conditions or use the default.

## Verification
- Confirm the meeting time is strictly before 09:00 on the day after check-in.
- Ensure no higher-priority condition (b, c, d, e, f) is true and overrides a.

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence.
- Does not override other conditions if they are true and evaluated first.
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).

## Output
Songting Hotel
