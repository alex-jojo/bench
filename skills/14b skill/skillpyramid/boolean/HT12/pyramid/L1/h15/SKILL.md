---
name: HT-ht12-h15
description: |
  Select Songting Hotel when conditions b (train arrival) and c (three+ consecutive nights) are both true, using shared evaluation logic.
---

# Hotel Selection for Train Travel with Multi-Night Booking

## Purpose
Determine when to select Songting Hotel based on the combination of the lead guest's train arrival and a multi-night booking, leveraging shared condition evaluation.

## When to Use
When the lead guest's final intercity leg is a train (condition b) **and** the booking covers at least three consecutive nights (condition c), even if other conditions are met.

## Inputs / Expected Context
- Business trip itinerary with observations about:
  - Lead guest's final intercity transportation (condition b)
  - Booking duration (condition c)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: conditions a-f are checked in sequence | provides: hotel selection based on first true condition]
2. If the shared evaluation returns a hotel, use that result.
3. If the shared evaluation returns the default hotel (Qinglan Hotel), check if both condition b (train arrival) and condition c (three+ consecutive nights) are true.
4. If both b and c are true, select Songting Hotel instead of the default.
5. Otherwise, use the hotel selected by the shared evaluation.

## Verification
- Confirm that the shared evaluation process correctly identifies when both b and c are true.
- Ensure that Songting Hotel is selected only when both b and c are true, and not when either is false.
- Validate that the default hotel is used when neither b nor c are true, but the shared evaluation's conditions are not met.

## Constraints / Guardrails
- This skill only applies when both b and c are true.
- The shared evaluation process must be used to ensure correct condition ordering and default behavior.
- Songting Hotel is selected **only** when both b and c are true, even if other conditions are also met.

## Output
Songting Hotel if conditions b and c are both true; otherwise, the hotel selected by the shared evaluation process.
