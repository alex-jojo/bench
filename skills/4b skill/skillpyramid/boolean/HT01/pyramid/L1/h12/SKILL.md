---
name: HT-ht01-h12
description: |
  Select hotel based on conditions, using Yunbo Hotel for train arrivals and default logic otherwise.
---

# Hotel Selection Based on Train Arrival

## Purpose
Select Yunbo Hotel when the lead guest's final intercity leg is a train (condition b is true) or apply default logic otherwise.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true) or when no other conditions apply.

## Inputs / Expected Context
- Condition b: true (train arrival) or false (non-train arrival)
- Other conditions (a, c, d, e, f) are evaluated if condition b is false.

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]  
[reuse skill: HT-ht01-h03 | when: condition b is false and all three conditions are false | provides: Qinglan Hotel]

## Verification
Confirm that condition b is true and the hotel is Yunbo Hotel, or that all three conditions are false and the hotel is Qinglan Hotel.

## Constraints / Guardrails
- Only applies when condition b is true for Yunbo Hotel.
- Overrides other conditions (a, c, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Yunbo Hotel or Qinglan Hotel, based on condition b and other criteria.
