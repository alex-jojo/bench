---
name: train-arrival-songting-selection
description: |
  Selects Songting Hotel when the lead guest arrives by train (condition b is true) and it is the first true condition.
---

# Train-Arrival-Songting-Selection

## Purpose
Selects Songting Hotel when the lead guest arrives by train (condition b is true) and it is the first true condition.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true).
- When condition b is the first true condition among a, b, c, or d.

## Inputs / Expected Context
- Condition b (train arrival) is true.
- Other conditions (a, c, d, e, f) are false or irrelevant.

## Workflow
1. Check if condition b (train arrival) is true.
2. [reuse skill: train-arrival-hotel-selection | when: condition b is true | provides: hotel selection based on first true condition]
3. If other conditions (a, c, d, e, f) are also true, evaluate them in order but condition b takes precedence.

## Verification
- Confirm that condition b is true and is the first true condition.
- Ensure the selected hotel aligns with the first true condition (Songting Hotel in this case).

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.
- Does not override other conditions if they are also true but not evaluated first.

## Output
[reuse skill: train-arrival-hotel-selection | when: condition b is true | provides: hotel selection based on first true condition]
