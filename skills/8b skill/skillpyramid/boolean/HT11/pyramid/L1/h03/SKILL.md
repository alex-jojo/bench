---
name: ht11-h03
description: |
  Selects hotel based on condition evaluation logic for instance where all conditions are false
---

# Hotel Selection for Default Case

## Purpose
Determines the appropriate hotel when all conditions (a-f) are false by delegating to the shared condition evaluation logic.

## When to Use
- When all six conditions (a, b, c, d, e, f) are false
- When the default hotel selection needs to be determined

## Inputs / Expected Context
- Observations about meeting times (a), intercity transport (b), stay duration (c), arrival times (d), first visit status (e), and group size (f)
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: all conditions are false | provides: default hotel selection]
2. Use the output of the condition evaluation logic as the final hotel selection

## Verification
- Confirm that all conditions (a-f) are explicitly false
- Validate that the default hotel selection matches the evaluation logic's output

## Constraints / Guardrails
- Must ensure all conditions are explicitly false before delegation
- Cannot override the evaluation logic's default selection
- Requires proper mapping of hotel options in the evaluation logic

## Output
Hotel name selected through the condition evaluation logic's default mechanism
