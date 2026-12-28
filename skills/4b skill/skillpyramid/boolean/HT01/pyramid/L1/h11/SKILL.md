---
name: HT-ht01-h11
description: |
  Select the hotel based on the lead guest's train arrival (condition b) when other conditions are not met.
---

# Hotel Selection for Train Arrival Scenario

## Purpose
Select the hotel based on the lead guest's train arrival (condition b) when other conditions are not met.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true) and other conditions (a, c, d, e, f) are not applicable.

## Inputs / Expected Context
- Condition b: true (train arrival)
- Other conditions (a, c, d, e, f): irrelevant in this case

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
