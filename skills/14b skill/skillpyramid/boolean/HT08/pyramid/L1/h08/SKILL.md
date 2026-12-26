---
name: HT-ht08-h08
description: |
  Select Hechuan Hotel if condition a (early meeting) is true via [reuse skill: evaluate-condition-a-check | when: check meeting time against 09:00 cutoff | provides: boolean result for condition a]
---

# Hotel Selection Rule H08

## Purpose
Select Hechuan Hotel when condition a (meeting starts strictly before 09:00 on the morning after check-in) is true, based on pre-validated condition evaluation.

## When to Use
When evaluating hotel options and condition a is the first true condition in the ordered list of selection criteria.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- [reuse skill: evaluate-condition-a-check | when: check meeting time against 09:00 cutoff | provides: boolean result for condition a]

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: check meeting time against 09:00 cutoff | provides: boolean result for condition a]
2. If condition a returns true, select Hechuan Hotel
3. If condition a returns false, defer to subsequent conditions in the ordered list

## Verification
Confirm that Hechuan Hotel is selected only when evaluate-condition-a-check returns true and no earlier conditions were triggered.

## Constraints / Guardrails
- Only applies when condition a is the first true condition
- Does not consider other conditions (b, c, d, e, f) directly
- Relies on accurate input data from evaluate-condition-a-check

## Output
Hechuan Hotel selection decision when condition a is true
