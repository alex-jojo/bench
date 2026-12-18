---
name: HT-ht10-h08
description: |
  Selects Qinglan Hotel when condition a is the first true condition in the evaluation sequence
---

## Purpose
Selects Qinglan Hotel when condition a (early meeting) is the first true condition in the evaluation sequence.

## When to Use
When condition a is the first true condition among a, b, and c during hotel selection.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition b: Train intercity leg (true for trains, false for coach/flight/car)
- Condition c: At least three consecutive nights

## Workflow
1. [reuse skill: condition-order-evaluation | when: evaluating conditions a, b, c | provides: first true condition]
2. If the first true condition is a, select **Qinglan Hotel**.
3. If the first true condition is not a, defer to other condition-specific skills.

## Verification
Confirm that the first true condition is a, and that **Qinglan Hotel** is selected accordingly.

## Constraints / Guardrails
- Only applies when condition a is the first true condition.
- Relies on condition-order-evaluation to determine the first true condition.

## Output
**Qinglan Hotel** when condition a is the first true condition.
