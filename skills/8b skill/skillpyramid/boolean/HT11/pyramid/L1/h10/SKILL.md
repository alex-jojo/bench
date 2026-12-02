---
name: ht-ht11-h10
description: |
  Selects Hechuan Hotel when condition c (three consecutive nights) is the first true condition by reusing the shared condition evaluation logic.
---

# HT-ht11-h10 Hotel Selection Rule

## Purpose
Selects Hechuan Hotel when the booking covers at least three consecutive nights (condition c) by reusing the shared condition evaluation logic.

## When to Use
- When the booking includes at least three consecutive nights
- When other conditions (a, b, d, e, f) are false

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition c is true | provides: hotel selection based on first true condition]
2. If condition c is the first true condition in the evaluation sequence, return **Hechuan Hotel**

## Verification
- Confirm condition c is true and all prior conditions (a, b, d, e, f) are false
- Validate that the selection matches the mapped hotel for condition c

## Constraints / Guardrails
- Must delegate condition evaluation to the shared logic
- Only applies when condition c is the first true condition in the sequence
- Assumes condition-evaluation-logic correctly prioritizes a > b > c > d > e > f

## Output
**Hechuan Hotel** when condition c is the first true condition in the evaluation sequence
