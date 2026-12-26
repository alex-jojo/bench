---
name: HT-ht07-h15
description: |
  **Skill for Future Cases:** Select Yunbo Hotel when e, c, and d are true, with fallback to default Qinglan Hotel if conditions are unmet.
---

# Hotel Selection for First-Time Visitors with Late Arrival

## Purpose
Select Yunbo Hotel when the lead guest is visiting the destination for the first time (e = true), the booking includes at least three consecutive nights (c = true), and the hotel arrival occurs at or after 22:00 on the check-in date (d = true). If these conditions are unmet, fall back to the default Qinglan Hotel selection.

## When to Use
This skill applies when evaluating hotel selection for a first-time visitor with a late arrival and a multi-night stay. It ensures proper fallback to Qinglan Hotel if conditions are not met.

## Inputs / Expected Context
- Observations of conditions e (first-time visit), c (three consecutive nights), and d (arrival after 22:00).
- Context of the evaluation order (a → b → c → default).

## Workflow
1. Verify that e (first-time visit), c (three consecutive nights), and d (arrival after 22:00) are all true.
2. If true, select Yunbo Hotel as the required option.
3. If any of e, c, or d are false, proceed to evaluate other conditions in the ordered sequence (a → b → c → default).
4. If all six conditions (a-f) are false, [reuse skill: default-qinglan-hotel-selection | when: all conditions (a-f) are false | provides: default hotel selection].

## Verification
- Confirm e, c, and d are explicitly true for Yunbo Hotel selection.
- Ensure fallback to default Qinglan Hotel is triggered when conditions are unmet, using historical data from trajectory H15.

## Constraints / Guardrails
- This skill is only applicable when evaluating the specific combination of e, c, and d.
- Fallback to default Qinglan Hotel must only occur after all conditions are explicitly evaluated in order.

## Output
Yunbo Hotel is selected when e, c, and d are true; otherwise, the default Qinglan Hotel is selected based on condition evaluation order.
