---
name: ht-ht02-h07
description: |
  Excludes Hechuan Hotel through condition evaluation using core sequential logic
---

# Hotel Exclusion Rule for HT02-H07

## Purpose
Trigger condition evaluation to ensure Hechuan Hotel is excluded when condition d (arrival ≥22:00 on check-in) is the first true condition in the sequence, relying on hotel mappings defined in higher-level skills.

## When to Use
When validating hotel selection for trajectory H07 with condition combinations that require Hechuan Hotel exclusion based on arrival time.

## Inputs / Expected Context
- Boolean status of conditions a through f (meeting time, intercity transport mode, consecutive nights, arrival time, first visit, group size)
- Access to [reuse skill: core-condition-evaluation-logic | when: condition evaluation | provides: first true condition in a→b→c→d→e→f sequence]

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: condition evaluation | provides: first true condition in a→b→c→d→e→f sequence]
2. Verify that the evaluation process returns condition d (arrival ≥22:00 on check-in date) as the first true condition
3. Confirm that hotel mappings in higher-level skills exclude Hechuan Hotel when condition d is true

## Verification
Ensure the core evaluation framework returns condition d as the first true condition (requiring a, b, c to be false and d to be true), and that this triggers Hechuan Hotel exclusion through higher-level mappings.

## Constraints / Guardrails
- Only applicable when condition d is the first true condition in the sequence
- Relies on hotel mappings in higher-level skills for exclusion logic
- Does not override the shared evaluation sequence or default hotel selection

## Output
Confirmation that Hechuan Hotel is excluded when condition d is the first true condition through the core evaluation process
