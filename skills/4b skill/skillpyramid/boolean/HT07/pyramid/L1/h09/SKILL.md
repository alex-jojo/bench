---
name: HT-ht07-h09
description: |
  Selects the correct hotel based on trip itinerary conditions, incorporating the Songting Hotel rule for first-meeting-time scenarios through reuse of a shared condition evaluation skill.
---

# Hotel Selection for Business Trip Itinerary

## Purpose
Determines the contract hotel by evaluating trip conditions in order, delegating condition-based logic to a shared skill for reusability.

## When to Use
When evaluating hotel selection conditions for a business trip itinerary, prioritizing the first true condition (a, b, c, d, e, f) with the Songting Hotel rule applied when condition a is true via a shared skill.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Conditions b, c, d, e, f: Evaluated in order if condition a is false
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: a is true | provides: Songting Hotel]
2. If all conditions are false, default to "Qinglan Hotel"

## Verification
- Confirm meeting time is strictly before 09:00 when condition a is true
- Ensure the reuse reference correctly delegates to the shared condition evaluation skill
- Validate that the shared skill handles all condition evaluations and overrides when necessary
- Check that the default hotel selection is used only when no conditions are met

## Constraints / Guardrails
- The Songting Hotel rule only applies when condition a is true and not overridden by other conditions
- Condition evaluation order must remain unchanged
- Reuse reference must not alter original condition logic or priority rules
- Preserves the original skill's context-handling capabilities

## Output
The contract hotel name based on the first true condition from a to f, with Songting Hotel selected when condition a is true or defaulting to Qinglan Hotel if none apply
