---
name: HT-ht08-h14
description: |
  **Skill:** Select Songting Hotel if condition a is true via reusable evaluation
---

# Hotel Selection Based on Condition A

## Purpose
Select **Songting Hotel** when condition a (meeting starts strictly before 09:00 on the morning after check-in) is true, using a shared evaluation capability.

## When to Use
When the first priority in hotel selection logic is to check if a meeting starts before 09:00 the morning after check-in.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- [reuse skill: evaluate-condition-a-check | when: condition a evaluation needed | provides: boolean result for condition a]

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: condition a evaluation needed | provides: boolean result for condition a]
2. If the result is true, select **Songting Hotel**
3. If false, proceed to evaluate subsequent conditions in order

## Verification
Confirm that the evaluation of condition a is delegated to the shared `evaluate-condition-a-check` skill and that Songting Hotel is selected when condition a is true (as in trajectory H14).

## Constraints / Guardrails
- This skill only applies when condition a is the first true condition in the evaluation sequence
- Other conditions (e.g., e, f) are irrelevant due to ordered evaluation
- Relies on the shared `evaluate-condition-a-check` skill for accurate condition a evaluation

## Output
**Songting Hotel** if condition a is true, otherwise no selection (proceed to next condition)
