---
name: HT-ht08-h10
description: |
  **Provisional Skill for Instance H10** with centralized condition evaluation
---

# Provisional Skill for Instance H10
## Purpose
Select **Hechuan Hotel** when the lead guest arrives after 22:00 on the check-in date (condition `d = true`) and the stay includes at least three consecutive nights (condition `c = true`). Uses centralized condition evaluation via atomic checks.

## When to Use
When evaluating conditions `d` and `c` for hotel selection.

## Inputs / Expected Context
- Hotel arrival date and time
- Check-in and check-out dates
- Booking confirmation details

## Workflow
1. [reuse skill: atomic-condition-check | when: condition d | provides: verify arrival after 22:00]
   - Input: arrival date/time, check-in date
2. [reuse skill: atomic-condition-check | when: condition c | provides: verify three-night stay]
   - Input: check-in date, check-out date
3. If both evaluations return true, select **Hechuan Hotel**.

## Verification
- Confirm arrival time against 22:00 on check-in date via atomic-condition-check (d).
- Confirm three-night stay via atomic-condition-check (c) using booking dates.
- Ensure atomic-condition-check is called with correct parameters for each condition.

## Constraints / Guardrails
- Only applies when `d` and `c` are true.
- Does not consider other conditions (`a`, `b`, `e`, `f`) for this selection.
- Parameters passed to atomic-condition-check must match required input formats.

## Output
**Hechuan Hotel** when conditions `d` and `c` are true.
