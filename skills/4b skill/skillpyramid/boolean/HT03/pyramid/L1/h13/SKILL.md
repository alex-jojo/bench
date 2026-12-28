---
name: HT-ht03-h13
description: |
  Selects the hotel based on the lead guest's train arrival (condition b) when it is the first true condition, delegating to the train-arrival-songting-selection skill.
---

# Train Arrival Hotel Selection (HT-ht03-h13)

## Purpose
Determines the hotel based on the lead guest's train arrival (condition b) when it is the first true condition, using a reusable logic component.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true).
- When condition b is the first true condition among a, b, c, or d.

## Inputs / Expected Context
- Condition b (train arrival) is true.
- Other conditions (a, c, d, e, f) are false or irrelevant.

## Workflow
1. Check if condition b (train arrival) is true.
2. [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on condition b]
3. The hotel is determined by the train-arrival-songting-selection skill's logic.

## Verification
- Confirm that condition b is true and is the first true condition.
- Ensure the selected hotel aligns with the first true condition (Songting Hotel in this case).

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.
- Does not override other conditions if they are also true but not evaluated first.

## Output
- The hotel is selected based on condition b (train arrival) as the first true condition, determined by the train-arrival-songting-selection skill.
