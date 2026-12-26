---
name: HT-ht08-h05
description: |
  **Provisional Skill for Instance H05** with delegated condition a evaluation
---

# Provisional Skill for Instance H05

## Purpose
Select **Yunbo Hotel** when the lead guest's first visit to the city (`e = true`) and the meeting starts strictly before 09:00 on the morning after check-in (`a = true`), using a delegated condition check.

## When to Use
When evaluating hotel selection for instance H05, specifically when `e = true` and condition a applies.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- Lead guest's first visit status (`e`)
- Arrival time (for `d` evaluation)
- Travel method (for `b` evaluation)
- Number of travelers (`f`)
- Consecutive nights (`c`)

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: assessing hotel selection | provides: condition a evaluation]
2. Confirm `e = true` (first visit to the city)
3. If condition a is true (from step 1) and `e = true`, prioritize **Yunbo Hotel** over **Songting Hotel**
4. If condition a is false or `e = false`, fall back to default logic (Qinglan Hotel or other conditions)

## Verification
Ensure the reuse reference to `evaluate-condition-a-check` correctly determines `a = true` (e.g., meeting at 08:30) and that `e = true` triggers Yunbo Hotel selection.

## Constraints / Guardrails
- Delegates condition a evaluation to `evaluate-condition-a-check` skill
- Does not override `e` logic even if `a` is true
- Default behavior remains unchanged if `a` or `e` are false

## Output
Hotel selection decision based on `e` and condition a evaluation, with **Yunbo Hotel** prioritized when both are true.
