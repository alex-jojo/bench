---
name: HT-ht09-h02
description: |
  Selects Songting Hotel when condition a is true using shared condition-to-hotel logic.
---

# Hotel Selection for Condition a

## Purpose
Selects Songting Hotel when condition a (meeting starts before 09:00 on the day after check-in) is true.

## When to Use
When evaluating a business trip itinerary where condition a is the first true condition.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mapping rules for each condition

## Workflow
[reuse skill: condition-to-hotel-selector | when: condition a is true | provides: hotel selection based on first true condition]

## Verification
Confirm the selected hotel matches the first true condition's mapping or the default logic.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order: a → b → c.
- Default logic is only used when all three conditions are false.
- Must be paired with condition-specific hotel mappings for accurate results.

## Output
The hotel selected based on the first true condition or default logic.
