---
name: ht-ht02-h11
description: |
  Select Qinglan Hotel when core condition evaluation returns 'b' (train arrival)
---

# Hotel Selection for Instance H11

## Purpose
Determine the correct contract hotel for business trips where the core condition evaluation identifies 'b' (intercity train as final leg) as the first true condition

## When to Use
When the core condition evaluation logic returns 'b' (train arrival) as the first true condition in the sequence a→b→c→d→e→f

## Inputs / Expected Context
- Boolean status of conditions a-f (meeting time, transport mode, nights, arrival time, first visit, group size)
- [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: first true condition in a→b→c→d→e→f sequence]

## Workflow
1. Input the boolean status of all six conditions (a-f)
2. [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: first true condition in a→b→c→d→e→f sequence]
3. Verify the evaluation sequence prioritizes 'b' (train arrival) as the first true condition
4. Confirm Qinglan Hotel is selected when the core logic returns 'b'

## Verification
Check that the evaluation process:
- Correctly identifies 'b' as the first true condition (train arrival)
- Selects Qinglan Hotel when 'b' is true
- Follows strict evaluation order (a→b→c→d→e→f) as managed by the core evaluation logic

## Constraints / Guardrails
- Must follow strict evaluation order (a→b→c→d→e→f) as managed by the core evaluation logic
- Cannot override Qinglan Hotel selection when 'b' is true
- Requires explicit hotel mapping configuration for condition combinations

## Output
Qinglan Hotel when core condition evaluation returns 'b'; otherwise follows default hotel selection rules
