---
name: HT-ht02-h03
description: |
  Selects Hechuan Hotel when condition c (three consecutive nights) is the first true condition in the evaluation priority
---

# Hotel Selection for Three Consecutive Nights

## Purpose
Selects Hechuan Hotel when the trip includes three consecutive nights (condition c) and it is the first true condition in the evaluation priority.

## When to Use
- When evaluating hotel selection for trips with three consecutive nights
- When condition c is the first true condition in the priority order (a → b → c → default)

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a, b, c, default | provides: first true condition]
2. If the first true condition is c, select **Hechuan Hotel**
3. If condition c is not the first true condition, defer to other condition-specific skills

## Verification
- Confirm condition c is the first true condition in the evaluation order
- Validate hotel selection matches Hechuan Hotel for condition c

## Constraints / Guardrails
- Requires condition-evaluation-priority to determine condition order
- Only applies when condition c is the first true condition
- Hotel mapping is task-specific and not defined in this skill

## Output
Hotel selection based on condition c being the first true condition in the evaluation priority
