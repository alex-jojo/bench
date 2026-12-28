---
name: HT-ht01-h07
description: |
  Select hotel based on condition a and condition b (train arrival) when applicable.
---

# Hotel Selection Based on Meeting Time and Train Arrival

## Purpose
Select hotel based on condition a (meeting time) and condition b (train arrival) when applicable.

## When to Use
When condition a is true (meeting starts before 09:00 on the day after check-in) and condition b is true (train arrival).

## Inputs / Expected Context
- Condition a: true (meeting starts before 09:00 on the day after check-in)
- Condition b: true (train arrival)
- Other conditions (c, d, e, f) are irrelevant in this case.

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]
[reuse skill: HT-ht01-h03 | when: condition a is true and condition b is false | provides: Hechuan Hotel]

## Verification
Confirm that condition a is true and condition b is true, then verify the hotel is Yunbo Hotel.

## Constraints / Guardrails
- Only applies when condition a is true.
- Overrides other conditions (c, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Yunbo Hotel
