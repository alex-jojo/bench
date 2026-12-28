---
name: HT-ht03-h17
description: |
  Evaluates conditions to determine the appropriate hotel, delegating to the train-arrival-songting-selection skill when the lead guest arrives by train and it is the first true condition.
---

# Hotel Selection Based on Travel Conditions

## Purpose
Evaluates conditions to determine the appropriate hotel, delegating to the train-arrival-songting-selection skill when the lead guest arrives by train and it is the first true condition.

## When to Use
- When evaluating hotel selection based on the lead guest's travel conditions.
- Specifically, when the lead guest's final intercity leg is a train (condition b is true) and it is the first true condition.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f as defined in the task.
- The lead guest's arrival method and meeting time.

## Workflow
1. Check if condition a (meeting before 09:00) is true.
   - If true, select hotel based on condition a.
2. If condition a is false, check if condition b (train arrival) is true.
   - [reuse skill: train-arrival-songting-selection when: condition b is true provides: hotel selection based on first true condition]
3. If condition b is true, proceed with the hotel selection from the reused skill.
4. If condition b is false, evaluate remaining conditions (c, d, e, f) in order.
   - Select hotel based on the first true condition or default.

## Verification
- Confirm that condition b is true and is the first true condition.
- Ensure the selected hotel aligns with the first true condition (Songting Hotel in this case).

## Constraints / Guardrails
- Only delegates to train-arrival-songting-selection when condition b is true and is the first true condition.
- Does not override other conditions if they are also true but not evaluated first.
- Assumes the train-arrival-songting-selection skill correctly maps train arrivals to the appropriate hotel.

## Output
- The hotel is selected based on the first true condition (a, b, c, d, e, f) or the default, with condition b delegating to the train-arrival-songting-selection skill for train arrivals.
