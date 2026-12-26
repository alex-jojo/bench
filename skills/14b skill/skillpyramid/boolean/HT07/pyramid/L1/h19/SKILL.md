---
name: HT-ht07-h19
description: |
  Select Hechuan Hotel when lead guest arrives by train (b = true), arrives after 22:00 on check-in date (d = true), and has a meeting next morning before 09:00 (a = true). Otherwise, reuse default Qinglan Hotel selection logic when all six conditions (a-f) are false.
---

# Hechuan Hotel Selection with Default Fallback

## Purpose
Determine Hechuan Hotel as the correct selection when specific arrival and meeting conditions are met, or fall back to Qinglan Hotel when all six conditions (a-f) are false.

## When to Use
Use this skill when evaluating hotel selection for a trip where the lead guest arrives by train after 22:00 on the check-in date and has an early morning meeting the next day. If none of these conditions apply, use the default Qinglan Hotel selection.

## Inputs / Expected Context
- Conditions a (meeting before 09:00), b (train arrival), and d (arrival after 22:00) must be evaluated.
- All six conditions (a-f) must be explicitly checked for the fallback logic.

## Workflow
1. Verify if conditions a (meeting before 09:00), b (train arrival), and d (arrival after 22:00) are all true.
2. If true, select Hechuan Hotel.
3. If any of the above conditions are false, check if all six conditions (a-f) are false.
4. If all six conditions are false, [reuse skill: default-qinglan-hotel-selection | when: all conditions (a-f) are false | provides: default hotel fallback].
5. If not all six conditions are false, further evaluation is required (not covered by this skill).

## Verification
- Confirm that Hechuan Hotel is selected only when a, b, and d are all true.
- Ensure the default Qinglan Hotel is selected only when all six conditions (a-f) are false.
- Validate against historical data where Hechuan Hotel was correctly selected for the specified conditions.

## Constraints / Guardrails
- This skill only applies to scenarios involving train arrivals (b = true) and specific timing overlaps (a and d).
- The fallback to Qinglan Hotel is strictly limited to cases where all six conditions (a-f) are false.
- Does not account for untested conditions like trip duration (c), first visit (e), or solo travel (f).

## Output
- "Hechuan Hotel" when conditions a, b, and d are true.
- "Qinglan Hotel" when all six conditions (a-f) are false.
