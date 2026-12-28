---
name: HT-ht11-h12
description: |
  Determines the contract hotel based on the first true condition in the ordered evaluation, delegating to the shared Hechuan Hotel selection logic for conditions c or b.
---

# HT-ht11-h12: Hotel Selection Based on Condition Evaluation

## Purpose
Determines the contract hotel by evaluating conditions in order, delegating to the shared Hechuan Hotel selection logic when conditions c (3 nights) or b (train arrival) are true.

## When to Use
- When the first true condition in the ordered evaluation (a, b, c, d, e, f) applies.
- Specifically, delegates to the shared Hechuan Hotel logic for conditions c or b.

## Inputs / Expected Context
- Condition a (boolean): Meeting starts before 09:00.
- Condition b (boolean): Lead guest's final intercity leg is a train.
- Condition c (boolean): Booking covers at least three consecutive nights.
- Condition d (boolean): Arrival at or after 22:00 on check-in date.
- Condition e (boolean): First visit to destination.
- Condition f (boolean): At least two people on trip.

## Workflow
1. Check if condition c (3 nights) is true. If yes, [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition c is true | provides: Hechuan Hotel selection].
2. If condition c is false, check if condition b (train arrival) is true. If yes, [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition b is true | provides: Hechuan Hotel selection].
3. If neither c nor b is true, evaluate remaining conditions (a, d, e, f) in order. Use the first true condition to determine the hotel.

## Verification
- Confirm that conditions c or b are true before delegating to the shared skill.
- Ensure the first true condition in the ordered evaluation is correctly applied.
- Validate that the hotel selection aligns with the feedback semantics (correct label confirmed or ruled out).

## Constraints / Guardrails
- Only applies when conditions c or b are true; otherwise, proceeds to evaluate other conditions.
- Does not override other conditions (e.g., condition a, d, e, f) if they are also true.
- Assumes the first true condition in the ordered evaluation is c or b when delegating to the shared skill.

## Output
The contract hotel is determined based on the first true condition in the ordered evaluation, with Hechuan Hotel selected when conditions c or b are true.
