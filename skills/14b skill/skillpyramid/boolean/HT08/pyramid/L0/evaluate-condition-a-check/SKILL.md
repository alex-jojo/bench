---
name: evaluate-condition-a-check
description: |
  Evaluate if a meeting starts strictly before 09:00 on the morning after check-in
---

# Evaluate Condition A Check

## Purpose
Determine whether condition a (meeting starts strictly before 09:00 on the morning after check-in) is true by verifying the meeting time against the 09:00 cutoff.

## When to Use
When assessing hotel selection logic, this check must be performed first to determine if condition a applies.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date

## Workflow
1. Confirm the meeting start time is on the morning after the scheduled check-in date
2. Compare the meeting time to 09:00
3. Return true if the meeting starts strictly before 09:00, false otherwise

## Verification
Check that the meeting time is validated against the 09:00 cutoff using local time at the destination.

## Constraints / Guardrails
- This skill only evaluates condition a, it does not select hotels
- The check is strictly time-based and does not consider other conditions
- The evaluation must use local time at the destination

## Output
Boolean result indicating whether condition a is true (true) or false (false)
