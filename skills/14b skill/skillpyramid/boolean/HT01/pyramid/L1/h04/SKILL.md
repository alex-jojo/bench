---
name: ht-ht01-h04
description: |
  Selects Hechuan Hotel when condition a is the first true condition in the evaluation order.
---

# Hotel Selection Rule for Hechuan Hotel

## Purpose
Apply the hotel selection rule for Hechuan Hotel when condition a (meeting starts before 09:00) is the first true condition in the priority order.

## When to Use
When the first true condition from the evaluation is 'a' (meeting starts before 09:00).

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]

## Workflow
1. Use the [reuse skill: evaluate-conditions-for-hotel-selection] to determine the first true condition
2. If the first true condition is 'a' (meeting starts before 09:00), select **Hechuan Hotel**
3. If any other condition is first true, apply the corresponding hotel rule

## Verification
- Confirm the first true condition is correctly identified as 'a'
- Validate that Hechuan Hotel is selected only when 'a' is the first true condition
- Ensure no other conditions override this rule

## Constraints / Guardrails
- Only applies when 'a' is the first true condition
- Requires all six facts (a-f) to be explicitly defined
- Does not handle hotel selection for other conditions

## Output
**Hechuan Hotel** when condition 'a' is the first true condition
