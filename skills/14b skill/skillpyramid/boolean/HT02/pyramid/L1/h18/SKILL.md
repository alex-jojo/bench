---
name: ht-ht02-h18
description: |
  Select Songting Hotel when core condition evaluation returns e (first visit) as the first true condition
---

# Hotel Selection for First Visit with 3+ Nights

## Purpose
Determine the contract hotel for trips where the lead guest is visiting the destination for the first time and the core condition evaluation returns e as the first true condition.

## When to Use
When the core condition evaluation logic returns e (first visit) as the first true condition, which requires that earlier conditions a→b→c→d are false and e is true.

## Inputs / Expected Context
- Boolean status of conditions a through f (meeting time, intercity transport mode, consecutive nights, arrival time, first visit, group size)
- Predefined hotel mappings for conditions (managed by [reuse skill: core-condition-evaluation-logic | when: condition evaluation | provides: first true condition])

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: condition evaluation | provides: first true condition]
2. If the evaluation returns e (first visit) as the first true condition, select Songting Hotel.
3. Confirm that Qinglan Hotel is excluded when d (arrival time) is false (arrival before 22:00 on check-in date).

## Verification
Validate that the core condition evaluation correctly identified e as the first true condition (with a→b→c→d all false) and selected Songting Hotel accordingly.

## Constraints / Guardrails
- Only applicable when e is the first true condition in the evaluation sequence
- Requires the core evaluation logic to correctly prioritize e over earlier conditions
- Assumes Qinglan Hotel is not mapped to e or any earlier condition

## Output
Songting Hotel, as determined by the core condition evaluation when e (first visit) is the first true condition
