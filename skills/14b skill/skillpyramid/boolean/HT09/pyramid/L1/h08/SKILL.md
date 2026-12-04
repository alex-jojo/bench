---
name: HT-ht09-h08
description: |
  Select Hechuan Hotel when three-night booking with two travelers
---

# Select Hechuan Hotel for Three-Night Group Booking

## Purpose
Select **Hechuan Hotel** when the booking covers at least three consecutive nights (`c = true`) and includes at least two travelers (`f = true`), using the shared condition evaluation logic.

## When to Use
When evaluating a business trip itinerary where:
- `c = true` (three consecutive nights)
- `f = true` (group of two or more travelers)
- Other conditions (`a`, `b`, `d`, `e`) are false

## Inputs / Expected Context
- Business trip itinerary with all six conditions (a-f) evaluated
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Predefined condition-hotel mapping for this specific scenario

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection logic]
2. Check if `c = true` AND `f = true` (three-night group booking)
3. If true, select **Hechuan Hotel** as the mapped option
4. If false, continue evaluating subsequent conditions per the shared logic

## Verification
- Confirm `c = true` and `f = true` in the itinerary
- Validate that the shared evaluation logic correctly identifies this condition as the first true match
- Ensure **Hechuan Hotel** is selected and no further conditions are evaluated

## Constraints / Guardrails
- Only applies when `c = true` and `f = true` are explicitly confirmed
- Requires all six conditions (a-f) to be evaluated in order
- Historical submission H08 incorrectly selected Yunbo Hotel, confirming Hechuan is correct for this mapping

## Output
**Hechuan Hotel** when conditions `c = true` AND `f = true` are satisfied
