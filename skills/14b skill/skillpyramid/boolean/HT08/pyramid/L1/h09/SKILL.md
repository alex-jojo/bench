---
name: HT-ht08-h09
description: |
  Select Qinglan Hotel if condition a is true based on shared evaluation
---

# Hotel Selection Based on Condition A

## Purpose
Select **Qinglan Hotel** when condition a (meeting starts strictly before 09:00 on the morning after check-in) is true, using a shared evaluation capability.

## When to Use
When the first meeting after check-in starts before 09:00 local time, and condition a takes precedence in hotel selection logic.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- [reuse skill: evaluate-condition-a-check | when: assessing condition a | provides: boolean result for condition a]

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: assessing condition a | provides: boolean result for condition a]
2. If the result is true, select **Qinglan Hotel**
3. If false, proceed to evaluate subsequent conditions in order

## Verification
Confirm that the reuse reference correctly identifies condition a status and triggers Qinglan Hotel selection when true.

## Constraints / Guardrails
- Relies on shared evaluation of condition a through reuse reference
- Only applies when condition a is true (other conditions are evaluated later)
- Does not handle hotel selection for other conditions

## Output
**Qinglan Hotel** if condition a is true, otherwise defer to subsequent condition checks
