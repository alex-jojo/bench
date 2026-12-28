---
name: hotel-selection-train-arrival
description: |
  Select Yunbo Hotel when the lead guest's final intercity leg is a train (condition b is true).
---

# Hotel Selection Based on Train Arrival

## Purpose
Select Yunbo Hotel when the lead guest's final intercity leg is a train (condition b is true).

## When to Use
When the lead guest's final intercity leg is a train (condition b is true).

## Inputs / Expected Context
- Condition b: true (train arrival)
- Other conditions (a, c, d, e, f) are irrelevant in this case.

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]

## Verification
Confirm that condition b is true and the hotel is Yunbo Hotel.

## Constraints / Guardrails
- Only applies when condition b is true.
- Overrides other conditions (a, c, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Yunbo Hotel
