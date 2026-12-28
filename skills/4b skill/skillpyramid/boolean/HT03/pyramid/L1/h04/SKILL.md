---
name: HT-ht03-h04
description: |
  Determines the hotel based on the lead guest's train arrival (condition b) and group size (condition f) when they are the first true conditions.
---

# Business Trip Hotel Selection

## Purpose
Selects the hotel based on the lead guest's train arrival (condition b) and group size (condition f) when they are the first true conditions.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true).
- When condition b is the first true condition among a, b, c, d, e, or f.

## Inputs / Expected Context
- Condition b (train arrival) is true.
- Condition f (at least two travelers) is true.
- Other conditions (a, c, d, e) are false or irrelevant.

## Workflow
1. Check if condition a (meeting before 09:00) is true. If true, select hotel based on a.
2. Check if condition b (train arrival) is true. If true, [reuse skill: train-arrival-songting-selection | when: condition b is true and is first true | provides: hotel selection based on train arrival and group size].
3. If condition b is false, check condition c (three consecutive nights) and d (arrival at or after 22:00). If true, select hotel based on c and d.
4. If condition e (first visit) is true, select hotel based on e.
5. If no conditions are true, use default hotel selection.

## Verification
- Confirm that condition b is true and is the first true condition.
- Ensure the selected hotel aligns with the first true condition (train arrival and group size).

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.
- Does not override other conditions if they are also true but not evaluated first.
- Assumes all hotels are within budget and available.

## Output
- The hotel is selected based on the first true condition, with priority given to condition b (train arrival) and condition f (group size) when both are true.
