---
name: HT-ht02-h10
description: |
  Selects Hechuan Hotel when condition b (train arrival) is the first true condition in the evaluation priority
---

# Hotel Selection for Train Arrival

## Purpose
Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b = true), following the condition evaluation priority order.

## When to Use
- When evaluating hotel selection for trips with train intercity legs
- When condition b is the first true condition in the evaluation sequence

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on check-in day
- Condition b: Train intercity leg (true for train, false for flight/coach)
- Condition c: Three consecutive nights
- Default: All conditions false

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a → b → c → default | provides: first true condition]
2. If the first true condition is **b**, select **Hechuan Hotel**
3. Otherwise, evaluate subsequent conditions or use default selection

## Verification
- Confirm condition b is the first true condition in the ordered evaluation
- Validate hotel selection matches Hechuan Hotel when b = true

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → default)
- No condition overrides the priority order
- Hotel mappings are task-specific and not defined in this skill

## Output
Hotel selection based on condition evaluation priority, with Hechuan Hotel as the mapped result for condition b
