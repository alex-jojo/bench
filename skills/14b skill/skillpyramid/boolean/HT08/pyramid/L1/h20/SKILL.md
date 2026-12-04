---
name: HT-ht08-h20
description: |
  **Hotel Selection Rule H20 with Atomic Condition Checks**
---

# Hotel Selection Rule H20
## Purpose
Select the correct hotel when the lead guest arrives after 22:00 on the check-in date (d = true) and their final intercity leg is a train (b = true). Avoid Hechuan Hotel in this scenario.

## When to Use
When evaluating hotel selection for a trip where both conditions d (late arrival) and b (train arrival) are true.

## Inputs / Expected Context
- Scheduled check-in date and time
- Hotel arrival date and time
- Lead guest's final intercity travel mode
- Meeting start time on the morning after check-in
- Group size (including lead guest)
- First visit status to destination
- Booking duration (number of nights)

## Workflow
1. Evaluate condition **d** (late arrival) using [reuse skill: atomic-condition-check | when: checking condition d | provides: boolean result for late arrival check].
   - Input: Hotel arrival date/time and scheduled check-in date.
2. Evaluate condition **b** (train arrival) using [reuse skill: atomic-condition-check | when: checking condition b | provides: boolean result for train arrival check].
   - Input: Lead guest's final intercity travel mode.
3. If both **d = true** and **b = true**, select a hotel other than Hechuan Hotel (based on feedback ruling out Hechuan for this scenario).
4. If either condition is false, proceed to evaluate other conditions (a, c, e, f) using atomic-condition-check as needed.

## Verification
- Confirm condition **d** is evaluated using atomic-condition-check with correct arrival data.
- Confirm condition **b** is evaluated using atomic-condition-check with correct travel mode.
- Ensure Hechuan Hotel is excluded when both d and b are true.

## Constraints / Guardrails
- Only applies when both **d** and **b** are true.
- Does not evaluate conditions **a, c, e, f** unless necessary.
- Depends on accurate inputs for atomic-condition-check.

## Output
Correct hotel selection (excluding Hechuan Hotel) when both d and b are true.
