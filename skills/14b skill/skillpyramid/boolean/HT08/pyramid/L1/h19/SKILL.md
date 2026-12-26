---
name: HT-ht08-h19
description: |
  Select Hechuan Hotel if condition a is true
---

# Hotel Selection Based on Condition A

## Purpose
Select **Hechuan Hotel** when condition a (meeting starts strictly before 09:00 on the morning after check-in) is true, as validated by the shared condition evaluation.

## When to Use
When condition a is true and no higher-priority conditions override the selection. This skill is specifically triggered by the outcome of condition a being true.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- [reuse skill: evaluate-condition-a-check | when: condition a is true | provides: boolean result]

## Workflow
1. Use [reuse skill: evaluate-condition-a-check] to determine if condition a is true
2. If result is true, select **Hechuan Hotel**
3. If result is false, proceed to evaluate other conditions (c, e, or default)

## Verification
Confirm that the hotel selection matches **Hechuan Hotel** when the reused condition a check returns true, as demonstrated in **H19** (meeting at 08:30).

## Constraints / Guardrails
- Only applies when condition a is true
- Does not handle cases where other conditions (c, e) take precedence
- Assumes the reused condition check is accurate

## Output
Hotel selection of **Hechuan Hotel** when condition a is true
