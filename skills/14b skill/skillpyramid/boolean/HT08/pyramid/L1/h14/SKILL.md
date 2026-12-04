---
name: HT-ht08-h14
description: |
  Select Songting Hotel if condition **a** (early meeting) is true using atomic condition checks.
---

# Hotel Selection for Instance H14
## Purpose
Select **Songting Hotel** when the lead guest's first meeting after check-in starts strictly before 09:00, using a shared atomic condition check for evaluation.

## When to Use
When evaluating condition **a** in the hotel selection process with reusable atomic checks.

## Inputs / Expected Context
- Condition identifier: **a**
- Scheduled check-in date and time
- Meeting start time on the morning after check-in

## Workflow
1. [reuse skill: atomic-condition-check | when: evaluating condition a | provides: condition a result]
2. If the result is **true**, select **Songting Hotel**.
3. If **false**, proceed to evaluate subsequent conditions or the default.

## Verification
- Confirm the atomic-condition-check correctly evaluates condition **a** against the check-in date and meeting time.
- Ensure the selection of **Songting Hotel** only occurs when condition **a** is explicitly true.

## Constraints / Guardrails
- Relies solely on the **atomic-condition-check** skill for condition **a** evaluation.
- Does not evaluate other conditions (**b**, **c**, **d**, **e**, **f**) in this rule.

## Output
**Songting Hotel** if condition **a** is true; otherwise, defer to subsequent rules or the default.
