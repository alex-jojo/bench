---
name: HT-ht12-h15
description: |
  Determine the required hotel based on condition c (three consecutive nights) mapping to Songting Hotel using standardized evaluation logic.
---

# Hotel Selection for Three-Night Stays

## Purpose
Select the contract hotel for a business trip when the lead guest's stay includes three consecutive nights (condition c = true), using a shared evaluation framework.

## When to Use
When the lead guest's stay includes three consecutive nights (condition c = true) and no higher-priority conditions (a, b, or d) are true in the evaluation sequence.

## Inputs / Expected Context
- Boolean values for conditions a-f (early meeting, train travel, 3+ nights, late arrival, first visit, group travel)
- Predefined condition-to-hotel mapping: condition c → Songting Hotel
- Default hotel label as fallback

## Workflow
[reuse skill: standardized-condition-evaluation | when: conditions a-f are evaluated | provides: hotel label based on first true condition]
1. Pass conditions a-f, the predefined mapping (condition c → Songting Hotel), and the default hotel label to the standardized condition evaluation framework.
2. The framework will return the hotel label mapped to the first true condition in the priority order a→b→c→d→e→f.

## Verification
Confirm that the standardized evaluation framework correctly identifies condition c as the first true condition and maps it to Songting Hotel when no higher-priority conditions (a, b, or d) are true.

## Constraints / Guardrails
- Assumes condition c is mapped to Songting Hotel in the predefined mappings
- Requires all six conditions to be explicitly evaluated in sequence
- Default hotel is only used when all conditions are false

## Output
The hotel label (Songting Hotel) determined by the standardized evaluation framework when condition c is the first true condition.
