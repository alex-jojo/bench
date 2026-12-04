---
name: HT-ht08-h09
description: |
  Select **Qinglan Hotel** if condition **a** (early meeting) is true, using a shared atomic condition check.
---

# Hotel Selection for Early Meeting
## Purpose
Select Qinglan Hotel when the first meeting after check-in starts strictly before 09:00 (condition a).

## When to Use
When evaluating hotel options and condition **a** is the first applicable rule.

## Inputs / Expected Context
- Condition identifier: 'a'
- Scheduled check-in date and time
- Meeting start time on the morning after check-in

## Workflow
1. [reuse skill: atomic-condition-check | when: evaluate condition a | provides: condition a result]
2. If the result is true (meeting starts before 09:00), select **Qinglan Hotel**.
3. If false, defer to other conditions (b, c, etc.) or the default.

## Verification
- Confirm the atomic-condition-check skill returns true for a meeting at 08:59.
- Ensure Qinglan Hotel is selected when condition a is met.

## Constraints / Guardrails
- Only applies when condition a is the first true rule in the evaluation sequence.
- Does not evaluate other conditions (b, c, d, e, f) directly.

## Output
Hotel label "Qinglan Hotel" if condition a is true.
