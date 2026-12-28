---
name: HT-ht03-h02
description: |
  Selects the hotel based on the lead guest's train arrival (condition b) when it is the first true condition, delegating to the train-arrival-songting-selection skill.
---

# HT-ht03-h02: Train Arrival Hotel Selection

## Purpose
Determines the hotel based on the lead guest's train arrival (condition b) when it is the first true condition, leveraging a reusable logic module for Songting Hotel selection.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true).
- When condition b is the first true condition among a, b, c, or d.

## Inputs / Expected Context
- Condition b (train arrival) is true.
- Other conditions (a, c, d, e, f) are false or irrelevant.

## Workflow
1. Check if condition b (train arrival) is true.
2. [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on first true condition]
3. If other conditions (a, c, d, e, f) are also true, evaluate them in order but condition b takes precedence.

## Verification
- Confirm that condition b is true and is the first true condition.
- Ensure the selected hotel is Songting Hotel as specified by the first true condition.

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.
- Does not override other conditions if they are also true but not evaluated first.

## Output
Selects Songting Hotel when condition b is true and is the first true condition.
