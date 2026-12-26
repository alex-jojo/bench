---
name: ht-ht02-h15
description: |
  Selects Hechuan Hotel when condition e (first visit) is the first true condition in the evaluation sequence
---

# HT-ht02-h15 Hotel Selection Rule

## Purpose
Determine if Hechuan Hotel should be selected based on the lead guest's first visit status (condition e) being the first true condition in the sequential evaluation.

## When to Use
When condition e (first visit) is true and all earlier conditions (a-d) are false, using the shared core evaluation logic.

## Inputs / Expected Context
- Boolean statuses of conditions a through f (managed by core-condition-evaluation-logic)
- Predefined hotel mapping for condition e → Hechuan Hotel
- [reuse skill: core-condition-evaluation-logic | when: condition evaluation sequence | provides: first true condition]

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: condition evaluation sequence | provides: first true condition]
2. If the evaluation result is condition e (first visit), return Hechuan Hotel as the selected contract hotel.

## Verification
Confirm that the core evaluation correctly identified condition e as the first true condition in the sequence a→b→c→d→e→f.

## Constraints / Guardrails
- This rule only applies when condition e is the first true condition in the sequence
- Must follow the strict evaluation order enforced by the core logic
- Default hotel selection remains undefined in this specific rule

## Output
Hechuan Hotel when condition e is the first true condition in the evaluation sequence
