---
name: HT-ht08-h15
description: |
  Select Songting Hotel if condition a is true, using delegated evaluation
---

# Hotel Selection Based on Condition A

## Purpose
Select Songting Hotel when condition a (meeting starts strictly before 09:00 on the morning after check-in) is true, delegating the evaluation to a shared capability.

## When to Use
When the first meeting occurs on the morning after check-in and starts before 09:00 local time.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- Hotel selection rules for other conditions (b, c, d, e, f)

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: check condition a | provides: boolean result]
2. If result is true, select **Songting Hotel**
3. If result is false, evaluate subsequent conditions (b, c, d, e, f) per hotel selection rules

## Verification
Confirm that the reuse call to evaluate-condition-a-check correctly identifies condition a status, and that Songting Hotel is selected when a is true.

## Constraints / Guardrails
- Only applies when condition a is the first evaluation criterion
- Does not handle hotel selection for other conditions directly
- Relies on correct implementation of evaluate-condition-a-check

## Output
Hotel label "Songting Hotel" when condition a is true, or fallback to other condition evaluations when false
