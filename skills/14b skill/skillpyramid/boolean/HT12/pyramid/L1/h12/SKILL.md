---
name: HT-ht12-h12
description: |
  Map condition a (early meeting after check-in) to Songting Hotel via shared evaluation framework.
---

# Hotel Selection for Early Meeting Cases

## Purpose
Trigger evaluation of condition `a` (meeting starts strictly before 09:00 on the morning after check-in) and delegate hotel selection to the shared evaluation framework.

## When to Use
When a trip includes a meeting at 08:59 or earlier on the day after check-in, and no other conditions have been evaluated yet.

## Inputs / Expected Context
- A business trip itinerary with:
  - Meeting time on the day after check-in
  - Check-in date and time
  - Lead guest's travel details

## Workflow
1. Check if the first meeting starts strictly before 09:00 on the morning after check-in (condition `a`).
2. If true, [reuse skill: ht-evaluate-conditions-in-order | when: condition a is true | provides: hotel selection based on evaluation order]
3. The shared evaluator will prioritize condition `a` and return **Songting Hotel** as the result.

## Verification
- Confirm that condition `a` is explicitly checked before delegation.
- Validate that the shared evaluator returns **Songting Hotel** when `a` is true.
- Ensure no local hotel selection logic remains in this skill.

## Constraints / Guardrails
- This skill only defines the mapping between condition `a` and **Songting Hotel**.
- All evaluation order and fallback logic are handled by the shared skill.
- Condition `a` must be explicitly checked before delegating to the shared evaluator.

## Output
Delegation to [reuse skill: ht-evaluate-conditions-in-order | when: condition a is true | provides: hotel selection based on evaluation order]
