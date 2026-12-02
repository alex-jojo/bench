---
name: ht-ht07-h14
description: |
  Selects Hechuan Hotel when the lead guest's train arrival (b = true) is the first true condition in the condition evaluation sequence.
---

# HT-ht07-h14 Hotel Selection

## Purpose
Selects Hechuan Hotel when the lead guest's train intercity leg (b = true) is the first true condition in the condition evaluation sequence.

## When to Use
When the lead guest arrives by train (b = true) and this condition is the first true among a, b, c, d, e, or f during hotel selection.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for train, false for flight/bus/car)
- Condition c: Booking covers at least three consecutive nights
- Condition d: Arrival at or after 22:00 on check-in date
- Condition e: Lead guest's first visit to the destination
- Condition f: At least two people on the trip
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: first true condition]
2. If the first true condition among a, b, c, d, e, or f is **b** (train arrival), select **Hechuan Hotel**.

## Verification
Confirm that Hechuan Hotel is selected only when **b = true** and is the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Relies on the condition-evaluation-process to enforce strict condition order (a > b > c > d > e > f).
- Assumes condition **b** is mapped to Hechuan Hotel in the evaluation logic.
- Does not override the default Qinglan Hotel if all conditions are false.

## Output
Selected hotel name (Hechuan Hotel)
