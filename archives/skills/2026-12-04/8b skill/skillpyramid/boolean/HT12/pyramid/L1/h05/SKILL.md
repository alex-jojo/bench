---
name: HT-ht12-h05
description: |
  Selects Qinglan Hotel as default when all conditions a, b, and c are false using priority evaluation
---

# Hotel Selection with Default Preference

## Purpose
Selects Qinglan Hotel as the default option when all priority conditions (a, b, c) are unmet, using enforced condition priority

## When to Use
When evaluating hotel options and all primary conditions (early meeting, train arrival, consecutive nights) are not satisfied

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: conditions a, b, c | provides: evaluation result]
2. If any condition is met, use associated hotel (handled by other skills)
3. If all conditions are false, select Qinglan Hotel as default

## Verification
Confirm Qinglan Hotel is selected when conditions a, b, and c are all false

## Constraints / Guardrails
- Only applies when all primary conditions are unmet
- Default selection is explicitly tied to Qinglan Hotel
- Does not override hotel mappings from other skills

## Output
Qinglan Hotel selection when all conditions a, b, and c are false
