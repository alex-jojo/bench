---
name: HT-ht08-h10
description: |
  Select Hechuan Hotel if trip includes three consecutive nights and lead guest arrives at or after 22:00 on check-in date, with condition a evaluation prioritized
---

# Hotel Selection for Hechuan Hotel (HT-ht08-h10)

## Purpose
Determine if Hechuan Hotel should be selected based on three consecutive nights and late-night arrival, with condition a evaluation as the first priority in the selection logic.

## When to Use
When evaluating hotel options for a trip that may qualify for Hechuan Hotel based on consecutive nights and arrival time, after first checking condition a.

## Inputs / Expected Context
- Scheduled check-in date
- Meeting start time (local to destination)
- Lead guest's arrival time at destination
- Number of consecutive nights booked

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: evaluating condition a | provides: boolean result]
2. If condition a is true, apply hotel selection logic based on condition a's outcome (not explicitly defined in this skill)
3. If condition a is false, check if both c (three consecutive nights) and d (arrival ≥22:00) are true
4. If c and d are both true, select Hechuan Hotel
5. If any condition fails, proceed to evaluate subsequent conditions

## Verification
- Confirm condition a was evaluated first using the dedicated skill
- Validate that c and d are only checked when condition a is false
- Ensure Hechuan Hotel is selected only when c and d are both true

## Constraints / Guardrails
- This skill only selects Hechuan Hotel when c and d are true (after condition a is false)
- Condition a evaluation must be completed before any other condition checks
- The check for three consecutive nights (c) must be evaluated after condition a

## Output
Hechuan Hotel selected if conditions c and d are true and condition a is false, otherwise proceed to evaluate other conditions
