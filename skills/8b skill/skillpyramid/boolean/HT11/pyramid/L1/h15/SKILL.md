---
name: ht-ht11-h15
description: |
  Selects Hechuan Hotel when condition a is the first true condition by reusing the shared condition evaluation framework
---

# HT-HT11-H15 Hotel Selection

## Purpose
Selects Hechuan Hotel when condition a is the first true condition in the evaluation sequence by reusing the shared condition evaluation framework.

## When to Use
- When a meeting starts strictly before 09:00 on the day after check-in
- As part of hotel selection workflow with condition evaluation logic

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Access to shared condition evaluation logic

## Workflow
1. [reuse skill: condition-evaluation-logic | when: any condition is true | provides: hotel selection]
2. If the first true condition in the evaluation sequence is a:
   - Return Hechuan Hotel as the selected option

## Verification
- Confirm condition a is the first true condition in the evaluation sequence
- Validate hotel selection matches Hechuan Hotel when condition a is the first true condition

## Constraints / Guardrails
- Only applies when condition a is the first true condition
- Relies on shared condition evaluation logic for full condition checking
- Does not handle hotel selection for other conditions

## Output
Hechuan Hotel when condition a is the first true condition in the evaluation sequence
