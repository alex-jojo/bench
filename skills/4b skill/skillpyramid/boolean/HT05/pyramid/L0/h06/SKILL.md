---
name: HT-ht05-h06
description: |
  Hotel Selection Based on First True Condition
---

## Purpose
Determine the correct hotel based on the first true condition among a, b, c, d, e, f. Specifically, when condition b (train arrival) is true, the hotel is Hechuan Hotel.

## When to Use
- The lead guest arrives by train (condition b is true).
- The first true condition among a, b, c, d, e, f is condition b.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Condition b: Train arrival (true for train, false for flight, coach, or car).
- Condition c: Booking covers at least three consecutive nights.
- Condition d: Arrival at or after 22:00 on the check-in date.
- Condition e: Lead guest's first visit to the destination city.
- Condition f: At least two people on the trip.

## Workflow
1. Evaluate conditions a, b, c, d, e, f in order.
2. If condition b is true (train arrival), [reuse skill: HT-ht05-h05 | when: b is true | provides: Hechuan Hotel].
3. If condition b is false, evaluate subsequent conditions (c, d, e, f) in order.
4. Use the first true condition to select the hotel, or default to the specified hotel if all conditions are false.

## Verification
- Confirm that the hotel selection aligns with the first true condition (b, c, d, e, f) or the default.
- Validate that the reuse reference to HT-ht05-h05 correctly maps condition b to Hechuan Hotel.

## Constraints / Guardrails
- Only use the reuse reference to HT-ht05-h05 when condition b is true.
- Ensure that other conditions (a, c, d, e, f) are evaluated only if condition b is false.
- Maintain the original logic for conditions a, c, d, e, f as per the task requirements.

## Output
- Hechuan Hotel when condition b (train arrival) is true.
- The first true condition's designated hotel if condition b is false.
- Default hotel if all conditions are false.
