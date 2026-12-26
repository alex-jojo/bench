---
name: HT-ht12-h10
description: |
  Determine the correct hotel when condition a (meeting starts before 09:00 after check-in) is true, ensuring Hechuan Hotel is excluded.
---

# Evaluate Hotel Selection with Condition a Constraint

## Purpose
Ensure that Hechuan Hotel is not selected when condition a (meeting starts strictly before 09:00 on the morning after check-in) is true, using the shared evaluation mechanism.

## When to Use
When the lead guest's first meeting starts strictly before 09:00 on the morning after check-in (a = true), and the task requires verifying that Hechuan Hotel is not the correct selection.

## Inputs / Expected Context
- A business trip itinerary with observations about:
  - Meeting time after check-in (condition a)
  - Lead guest's final intercity transportation (condition b)
  - Booking duration (condition c)
  - Hotel arrival time (condition d)
  - First visit status (condition e)
  - Number of travelers (condition f)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: evaluating hotel selection | provides: condition-based hotel mapping]
2. If the result from the shared evaluation is Hechuan Hotel and condition a is true, override the selection to exclude Hechuan Hotel.
3. Return the final hotel selection after applying the constraint.

## Verification
- Confirm that the shared evaluation mechanism is used to determine the initial hotel selection.
- Validate that Hechuan Hotel is excluded when condition a is true, even if the shared process would otherwise select it.
- Ensure the final hotel is one of Songting, Yunbo, or Qinglan when a = true.

## Constraints / Guardrails
- The exclusion of Hechuan Hotel when a = true must be applied after the shared evaluation process.
- The shared skill must be used as the primary decision-making mechanism.
- This rule only applies to cases where condition a is explicitly true.

## Output
The selected hotel name (Songting, Yunbo, or Qinglan) when condition a is true, or the hotel determined by the shared evaluation process when a is false.
