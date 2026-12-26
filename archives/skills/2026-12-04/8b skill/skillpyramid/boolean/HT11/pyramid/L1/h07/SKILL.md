---
name: ht-ht11-h07
description: |
  Selects \"Yunbo Hotel\" when conditions a, b, and c are all false by reusing shared condition evaluation logic.
---

# Hotel Selection Based on Condition a, b, and c

## Purpose
Selects the Yunbo Hotel when conditions a (meeting before 09:00), b (train intercity leg), and c (three consecutive nights) are all false, using shared condition evaluation logic.

## When to Use
- When evaluating hotel selection for trips where conditions a, b, and c are the primary factors
- When the default hotel is Yunbo Hotel

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a, b, c, d, e, f are evaluated | provides: hotel selection based on first true condition]
2. If the first true condition among a, b, c, d, e, f is not a, b, or c, select \"Yunbo Hotel\"

## Verification
- Confirm that conditions a, b, and c are all false
- Validate that \"Yunbo Hotel\" is selected when no earlier conditions are met

## Constraints / Guardrails
- Only evaluates conditions a, b, and c explicitly
- Relies on shared logic for full condition evaluation
- Assumes default hotel is Yunbo Hotel when no conditions are met

## Output
\"Yunbo Hotel\" when conditions a, b, and c are all false
