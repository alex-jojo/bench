---
name: HT-ht07-h13
description: |
  **Skill for Instance H13 with default fallback**
---

# Hotel Selection for Instance H13

## Purpose
Select Songting Hotel if condition a is true; otherwise, fall back to default Qinglan Hotel when conditions a, b, and c are all false.

## When to Use
Triggered when evaluating hotel selection for Instance H13, prioritizing condition a (early morning meeting) and defaulting to Qinglan Hotel when a, b, and c are false.

## Inputs / Expected Context
- Evaluation status of conditions a (early meeting), b (train arrival), and c (three-night stay)
- Meeting start time on the day after check-in
- Lead guest's intercity travel mode
- Booking duration

## Workflow
1. Check if condition **a** is true (meeting starts before 09:00 the day after check-in). If true, select **Songting Hotel**.
2. If **a** is false, check if conditions **b** and **c** are also false:
   - **b**: Lead guest's final intercity leg is not a train.
   - **c**: Booking does not cover at least three consecutive nights.
3. If **a**, **b**, and **c** are all false, [reuse skill: default-hotel-selection | when: all three conditions false | provides: Qinglan Hotel fallback].
4. If any of **b** or **c** are true, proceed to evaluate other conditions (not covered in this skill).

## Verification
- Confirm condition **a** is explicitly false before evaluating **b** and **c**.
- Ensure conditions **b** and **c** are both false to trigger the default fallback.
- Validate that no higher-priority conditions (d, e, f) have been evaluated as true.

## Constraints / Guardrails
- Only applies to Instance H13.
- Does not override conditions **d**, **e**, or **f** if they are true.
- Requires explicit confirmation that **a**, **b**, and **c** are all false before using the default.

## Output
- **Songting Hotel** if condition **a** is true.
- **Qinglan Hotel** via [reuse skill: default-hotel-selection] if **a**, **b**, and **c** are all false.
