---
name: HT-ht03-h12
description: |
  Evaluates conditions to determine the correct hotel based on the lead guest's travel details and arrival circumstances.
---

# HT-ht03-h12: Hotel Selection Based on Travel Conditions

## Purpose
Determines the correct hotel by evaluating a set of conditions in order, prioritizing the first true condition that applies to the scenario.

## When to Use
- When the lead guest's arrival method and trip details meet specific criteria.
- When the first true condition among a, b, c, d, e, or f determines the hotel selection.

## Inputs / Expected Context
- Condition a (meeting starts at 09:00) is true.
- Condition b (train arrival) is true.
- Condition c (three consecutive nights) is true.
- Condition d (arrival at 22:00 or later) is true.
- Condition e (first visit) is false.
- Condition f (at least two travelers) is true.

## Workflow
1. Check if condition a (meeting starts at 09:00) is true. If true, select the hotel associated with condition a.
2. If condition a is false, check if condition b (train arrival) is true. If true, [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on train arrival].
3. If condition b is false, check condition c (three consecutive nights). If true, select the hotel associated with condition c.
4. If condition c is false, check condition d (arrival at 22:00 or later). If true, select the hotel associated with condition d.
5. If all conditions are false, use the default hotel selection.

## Verification
- Confirm that the first true condition in the evaluation sequence is correctly applied.
- Ensure the reuse reference to train-arrival-songting-selection is triggered only when condition b is true and is the first true condition.
- Verify that Songting Hotel is selected when condition b is true and is the first true condition.

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition in the evaluation sequence.
- Does not override other conditions if they are also true but not evaluated first.
- Assumes all conditions are mutually exclusive and evaluated in the specified order.

## Output
- The hotel is selected based on the first true condition (a, b, c, d, e, or f) or the default, with condition b delegating to the train-arrival-songting-selection skill when applicable, resulting in Songting Hotel selection when condition b is the first true condition.
