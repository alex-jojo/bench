---
name: ht-ht01-h06
description: |
  Determines the correct hotel selection when condition a is true by reusing condition evaluation logic.
---

# Hotel Selection for Condition a

## Purpose
Identify the correct hotel when the first meeting starts strictly before 09:00 on the morning after check-in (a = true).

## When to Use
When condition a is true and the initial hotel selection attempt was incorrect (e.g., Hechuan Hotel was submitted but is invalid).

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]
2. Confirm the first true condition is a (meeting before 09:00)
3. Apply hotel selection logic specific to condition a
4. Return the correct hotel mapping for condition a (excluding Hechuan Hotel)

## Verification
- Confirm condition a is the first true condition
- Validate hotel mapping for condition a is correct
- Ensure Hechuan Hotel is excluded for this scenario

## Constraints / Guardrails
- Only applicable when condition a is the first true condition
- Requires explicit hotel mapping for condition a
- Cannot resolve hotel mappings for other conditions

## Output
The correct hotel selection for condition a (e.g., Songting, Yunbo, or Qinglan)
