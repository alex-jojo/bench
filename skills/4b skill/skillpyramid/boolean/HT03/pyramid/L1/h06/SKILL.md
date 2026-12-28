---
name: HT-ht03-h06
description: |
  Determines the correct hotel based on the first true condition among a, b, c, or the default, with delegation to train-arrival-songting-selection for train arrivals.
---

# HT-ht03-h06: Hotel Selection Logic

## Purpose
Selects the correct hotel based on the first true condition (a, b, c) or default, with delegation to a specialized skill for train arrivals.

## When to Use
- When evaluating hotel selection based on trip conditions.
- Specifically, when the lead guest's final intercity leg is a train (condition b is true) and it is the first true condition.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f.
- The lead guest's itinerary and check-in details.

## Workflow
1. Check if condition a (meeting before 09:00 on the morning after check-in) is true.
2. If condition a is true, evaluate the hotel selection logic as per the first true condition.
3. If condition a is false, check if condition b (train arrival) is true.
   [reuse skill: train-arrival-songting-selection | when: condition b is true and is the first true condition | provides: selects Songting Hotel when condition b is true and is the first true condition]
4. If condition b is true, delegate to the specialized skill for train arrivals.
5. If condition b is false, check condition c (at least three consecutive nights).
6. If none of a, b, c are true, use the default hotel selection logic.

## Verification
- Confirm that the first true condition (a, b, c) is correctly evaluated.
- Validate that the train-arrival-songting-selection skill is invoked only when condition b is true and is the first true condition.
- Ensure the default is applied when all conditions are false.

## Constraints / Guardrails
- Only delegates to train-arrival-songting-selection when condition b is true and is the first true condition.
- Maintains original logic for condition a and c.
- Does not override other conditions if they are also true but not evaluated first.

## Output
- The hotel selected based on the first true condition (a, b, c) or the default.
