---
name: HT-ht02-h14
description: |
  Selects Hechuan Hotel when condition b (train arrival) is true, using shared evaluation logic
---

# Hotel Selection for Train Arrival

## Purpose
Determine when to select Hechuan Hotel based on the lead guest arriving via intercity train, leveraging a shared condition evaluation framework.

## When to Use
When the lead guest arrives via train (b) and no higher-priority conditions (a, d, e, f) are true, with the shared evaluation logic confirming condition b is the first true in the sequence.

## Inputs / Expected Context
- Boolean status of conditions a through f
- Reuse of shared condition evaluation logic [reuse skill: core-condition-evaluation-logic | when: condition evaluation | provides: ordered truth check]

## Workflow
1. Delegate condition evaluation to the shared logic [reuse skill: core-condition-evaluation-logic | when: condition evaluation | provides: ordered truth check]
2. If the shared logic identifies condition b (intercity train arrival) as the first true condition, select Hechuan Hotel
3. If any higher-priority condition (a, d, e, or f) is true, follow the shared logic's hotel mapping for that condition

## Verification
Confirm that Hechuan Hotel is selected only when:
- Condition b is true and is the first true condition in the sequence
- No higher-priority condition (a, d, e, f) is true
- Evaluation followed the a→b→c→d→e→f sequence

## Constraints / Guardrails
- Must not override the shared evaluation order
- Only applies when condition b is true and no higher-priority conditions are met
- Does not handle default hotel selection

## Output
Hechuan Hotel when condition b is true and no higher-priority conditions apply
