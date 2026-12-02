---
name: ht-ht11-h14
description: |
  Selects Hechuan Hotel when condition a is true, leveraging shared condition evaluation logic
---

# HT-ht11-h14: Hechuan Hotel Selection

## Purpose
Selects Hechuan Hotel when condition a is true by reusing shared condition evaluation logic.

## When to Use
- When a meeting starts strictly before 09:00 on the day after check-in
- As part of hotel selection workflow with condition evaluation logic

## Inputs / Expected Context
- Observation about meeting time (a)
- Access to condition-evaluation-logic skill
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition a is true | provides: hotel selection]
2. Return hotel selected by the shared logic for condition a

## Verification
- Confirm condition a is the first true condition in the evaluation sequence
- Validate hotel selection matches Hechuan Hotel when condition a is met

## Constraints / Guardrails
- Only applies when condition a is the first true condition
- Requires access to condition-evaluation-logic skill
- Does not handle other conditions or defaults

## Output
Hotel name: Hechuan Hotel (when condition a is the first true condition)
