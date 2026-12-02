---
name: ht-ht11-h09
description: |
  Selects Yunbo Hotel when condition a is true using shared condition evaluation logic
---

# HT-ht11-h09: Yunbo Hotel Selection

## Purpose
Selects Yunbo Hotel when condition a (meeting before 09:00 on check-in day) is true, using shared condition evaluation logic.

## When to Use
- When condition a is true in the condition evaluation sequence
- As part of hotel selection workflow with shared condition logic

## Inputs / Expected Context
- Observation about meeting time (a)
- Access to condition-evaluation-logic skill
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition a is true | provides: hotel selection]
2. If the first true condition is a, select Yunbo Hotel
3. If condition a is false, allow evaluation logic to process remaining conditions

## Verification
- Confirm condition a is true in the evaluation sequence
- Validate hotel selection matches Yunbo Hotel when condition a is met

## Constraints / Guardrails
- Requires condition-evaluation-logic to be available
- Only applies when condition a is true
- Does not override evaluation logic for other conditions

## Output
Hotel name corresponding to condition a (Yunbo Hotel) when true
