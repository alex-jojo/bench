---
name: ht-ht06-h14
description: |
  Selects Hechuan Hotel when condition c (three consecutive nights) is the first true condition in the evaluation sequence
---

# Hotel Selection Based on Condition c

## Purpose
Selects Hechuan Hotel when the booking covers at least three consecutive nights, as determined by the condition evaluation sequence.

## When to Use
When evaluating hotel options for a business trip where the booking spans three or more consecutive nights.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: conditions a-f are evaluated | provides: first true condition's hotel]
2. If the first true condition is `c` (three consecutive nights), select **Hechuan Hotel**.

## Verification
Confirm that Hechuan Hotel is selected only when condition c is the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Relies on the condition-evaluation skill to determine the first true condition.
- Assumes condition c is explicitly mapped to Hechuan Hotel in the evaluation logic.
- Does not handle cases where condition c is false and other conditions are true.

## Output
Hechuan Hotel, selected when condition c is the first true condition in the evaluation sequence.
