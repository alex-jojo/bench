---
name: HT-ht01-h17
description: |
  **Skill:** Delegate hotel selection to the train-specific rule that specifies Yunbo Hotel when condition b is true.
---

# Hotel Selection Based on Train Arrival

## Purpose
Delegate hotel selection to the train-specific rule that specifies Yunbo Hotel when condition b is true.

## When to Use
When the intercity leg is a train (condition b is true) and the correct hotel is not Songting Hotel.

## Inputs / Expected Context
- Condition b: true (train arrival)
- The correct hotel is not Songting Hotel

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]

## Verification
Confirm that condition b is true and the hotel is Yunbo Hotel, excluding Songting Hotel.

## Constraints / Guardrails
- Only applies when condition b is true.
- Overrides other conditions (a, c, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Yunbo Hotel
