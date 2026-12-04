---
name: HT-ht08-h19
description: |
  Select Hechuan Hotel if the first meeting after check-in starts before 09:00 (condition a).
---

# Hotel Selection for Early Meeting
## Purpose
Select Hechuan Hotel when the lead guest's first meeting after check-in starts strictly before 09:00.

## When to Use
When evaluating hotel options for a trip where the first post-check-in meeting occurs early in the morning.

## Inputs / Expected Context
- Scheduled check-in date and time
- First meeting time after check-in
- Other conditions (c, e, f) for fallback evaluation

## Workflow
1. [reuse skill: atomic-condition-check | when: condition a | provides: boolean result]
2. If the atomic-condition-check returns true, select **Hechuan Hotel**.
3. If false, evaluate subsequent conditions (e.g., **e** for first visit, **c** for 3-night stay) or default to **Qinglan Hotel**.

## Verification
- Confirm the reuse of atomic-condition-check for condition a evaluation.
- Ensure Hechuan Hotel is selected when condition a is true.

## Constraints / Guardrails
- Only applies to the first meeting after check-in.
- Relies on accurate meeting time and check-in date data.
- Falls back to other conditions or default if condition a is false.

## Output
Hotel selection result (Hechuan Hotel if condition a is true, otherwise fallback options).
