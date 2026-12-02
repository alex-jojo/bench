---
name: HT-ht02-h07
description: |
  Determine the contract hotel based on the first true condition, with priority to condition a (meeting before 09:00) when applicable.
---

# HT-ht02-h07: Hotel Selection Logic

## Purpose
Select the contract hotel by evaluating conditions in order, with a priority check for condition a (meeting before 09:00) using a reusable skill.

## When to Use
- When determining the contract hotel based on the first true condition among a, b, c, d, e, f.
- Specifically, prioritize condition a (meeting before 09:00) and use the Songting Hotel selection when applicable.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Conditions b, c, d, e, f: Evaluated in order after a is determined.
- Other task state (e.g., check-in date, arrival time, lead guest details).

## Workflow
1. Check if condition a is true (meeting starts strictly before 09:00 on the morning after check-in).
   - If true, [reuse skill: select-songting-for-meeting-before-0900 | when: a is true | provides: Songting Hotel selection].
   - If false, proceed to evaluate conditions b, c, d, e, f in order.
2. For conditions b, c, d, e, f:
   - Use the first true condition to determine the hotel.
   - If multiple conditions are true, prioritize the order defined in the task rules.

## Verification
- Confirm that condition a is evaluated first and overrides other conditions if true.
- Validate that the reuse reference is only applied when condition a is the first true condition.
- Ensure the hotel selection logic aligns with the priority order of conditions (a > b > c > d > e > f).

## Constraints / Guardrails
- The reuse reference applies only when condition a is true and is the first valid condition.
- Other conditions (b, c, d, e, f) are evaluated only if condition a is false.
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later) when condition a is true.
- Does not override other conditions if they are true and evaluated first.

## Output
The contract hotel based on the first true condition in the evaluation sequence, with Songting Hotel selected when condition a is true and first valid.
