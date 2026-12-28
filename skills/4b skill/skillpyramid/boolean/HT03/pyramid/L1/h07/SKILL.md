---
name: HT-ht03-h07
description: |
  Selects the hotel based on the lead guest's train arrival (condition b) or meeting start time (condition a) as the first true condition.
---

# HT-ht03-h07 Rewritten

## Purpose
Determines the hotel based on the first true condition between train arrival (b) and meeting start time (a), delegating to specialized skills for condition b.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true) and is the first true condition.
- When the meeting starts strictly before 09:00 on the morning after check-in (condition a is true) and is the first true condition.

## Inputs / Expected Context
- Condition a (meeting before 09:00) and condition b (train arrival) are evaluated in order.
- Other conditions (c, d, e, f) are irrelevant unless condition b is false.

## Workflow
1. Check if condition b (train arrival) is true. If true, [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on first true condition].
2. If condition b is false, check condition a (meeting before 09:00). If true, select Qinglan Hotel.
3. If condition a is false, evaluate other conditions (c, d, e, f) in order, defaulting to Songting Hotel if none apply.

## Verification
- Confirm condition b is true and is the first true condition, or condition a is true and is the first true condition.
- Ensure the selected hotel aligns with the first true condition's logic.

## Constraints / Guardrails
- Only applies when condition b or a is true and is the first true condition.
- Delegates to [train-arrival-songting-selection] exclusively when condition b is true and first in evaluation.
- Does not override other conditions if they are also true but not evaluated first.

## Output
- Hotel selection based on the first true condition (b → Songting Hotel via train-arrival-songting-selection, a → Qinglan Hotel) or default to Songting Hotel.
