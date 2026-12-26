---
name: HT-ht08-h02
description: |
  Select Songting Hotel if condition a (early meeting after check-in) is true via reusable evaluation
---

# Hotel Selection for Songting Based on Condition A

## Purpose
Select Songting Hotel when condition a (meeting starts strictly before 09:00 on the morning after check-in) is true, using a reusable evaluation check.

## When to Use
When the first meeting after check-in starts before 09:00 local time, and no higher-priority conditions have been met.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- [reuse skill: evaluate-condition-a-check | when: meeting time check | provides: boolean result for condition a]

## Workflow
1. Use [reuse skill: evaluate-condition-a-check] to determine if condition a is true
2. If condition a is true, select Songting Hotel
3. If condition a is false, proceed to evaluate subsequent conditions (e.g., e or b) as needed

## Verification
Confirm that the reusable evaluation correctly identifies condition a status and that Songting Hotel is selected when a = true.

## Constraints / Guardrails
- Only applicable when condition a is the first-evaluated criterion
- Does not consider other conditions (e.g., e or b) if a is true
- Requires accurate local time data for meeting start time

## Output
Songting Hotel selection when condition a is true, or continuation to evaluate other conditions when a is false
