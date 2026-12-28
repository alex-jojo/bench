---
name: HT-ht03-h09
description: |
  Determines the hotel based on the lead guest's intercity leg type and first true condition.
---

# HT-ht03-h09: Hotel Selection Based on First True Condition

## Purpose
Selects the appropriate hotel based on the lead guest's intercity leg type and the first true condition among a, b, c, d, e, or f.

## When to Use
- When evaluating hotel selection for a business trip itinerary.
- When the lead guest's final intercity leg is a train (condition b is true).
- When the first true condition among a, b, c, d, e, or f is determined.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f (boolean values).
- The lead guest's final intercity leg type (train, flight, coach, etc.).

## Workflow
1. Check if condition b (train arrival) is true. If true, [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on first true condition].
2. If condition b is false, check condition a (meeting starts before 09:00 on the day after check-in). If true, select Songting Hotel.
3. If condition a is false, evaluate conditions c (three-night stay), d (arrival after 22:00), e (first visit), and f (multiple travelers) in order.
4. Use the first true condition's hotel selection as per the example.

## Verification
- Confirm that condition b is true and the train-arrival-songting-selection skill is used when applicable.
- Ensure that condition a is evaluated only if condition b is false.
- Validate that the selected hotel aligns with the first true condition in the sequence.

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.
- Does not override other conditions if they are also true but not evaluated first.
- Assumes the train-arrival-songting-selection skill correctly handles its conditions.

## Output
- The hotel is selected based on the first true condition among a, b, c, d, e, or f, with condition b prioritized when true.
