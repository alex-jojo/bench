---
name: HT-ht03-h03
description: |
  Determines the hotel based on the lead guest's arrival conditions, delegating to the train-arrival-songting-selection skill when applicable.
---

# HT-ht03-h03: Hotel Selection Based on Arrival Conditions

## Purpose
Selects the hotel based on the lead guest's arrival conditions, delegating to the train-arrival-songting-selection skill when the lead guest arrives by train and it is the first true condition.

## When to Use
- When the lead guest arrives by car (b = false) and the first true condition is d (arrival after 22:00).
- When the lead guest arrives by train (b = true), delegating to the train-arrival-songting-selection skill when it is the first true condition.

## Inputs / Expected Context
- Condition b (train arrival) is true or false.
- Other conditions (a, c, d, e, f) are evaluated in order.
- The lead guest's arrival time and status (first visit, group size, etc.).

## Workflow
1. Check if condition b (train arrival) is true.
   - If true, reuse [reuse skill: train-arrival-songting-selection | when: train arrival | provides: hotel selection based on condition b].
   - If false, proceed to evaluate other conditions in order (a, c, d, e, f).
2. Evaluate conditions a, c, d, e, f in sequence.
3. Use the first true condition to determine the hotel.
4. If no conditions are true, use the default hotel selection.

## Verification
- Confirm that condition b is true and the train-arrival-songting-selection skill is used when applicable.
- Ensure the selected hotel aligns with the first true condition (d for arrival after 22:00 in this case).

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.
- Does not override other conditions if they are also true but not evaluated first.
- Delegates to train-arrival-songting-selection only when condition b is true and is the first true condition.

## Output
- The hotel is selected based on the first true condition (d for arrival after 22:00 in this case) or the train-arrival-songting-selection skill when applicable.
