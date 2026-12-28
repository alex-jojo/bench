---
name: HT-ht07-h16
description: |
  Determines hotel selection when the lead guest's stay meets condition c (three consecutive nights) and Hechuan Hotel is invalid, delegating to condition evaluation logic.
---

# HT-ht07-h16: Hotel Selection for Three-Night Stay

## Purpose
Selects a hotel when the lead guest's stay meets condition c (three consecutive nights) and Hechuan Hotel is invalid, leveraging shared condition evaluation logic.

## When to Use
When condition c is true, Hechuan Hotel is invalid, and no other conditions (a, b, d, e, f) are true. Delegates to condition evaluation logic for hotel selection.

## Inputs / Expected Context
- Condition c: Three consecutive nights
- Hechuan Hotel is invalid
- Other conditions (a, b, d, e, f) are evaluated in order but not overriding this rule
- Lead guest's first visit (e) and intercity leg (b) are false
- Default (d) is false

## Workflow
1. Check if condition c is true (three consecutive nights)
2. If true, [reuse skill: hotel-selection-condition-evaluation | when: condition c is true and Hechuan Hotel is invalid | provides: Hotel selection based on first true condition a-f]
3. The shared condition evaluation skill handles all conditions a-f in order, applying the Songting Hotel rule for condition a
4. If all conditions are false, default to "Qinglan Hotel"

## Verification
- Confirm three consecutive nights (condition c) is true
- Ensure Hechuan Hotel is invalid
- Validate hotel selection matches the first true condition or default
- Confirm delegation to condition evaluation skill is correctly triggered

## Constraints / Guardrails
- Only applicable when condition c is true and Hechuan Hotel is invalid
- Delegates to hotel-selection-condition-evaluation only when condition c is true and Hechuan is invalid
- Preserves original condition evaluation order for conditions b-f
- Does not conflict with other condition-based hotel selections

## Output
"Songting Hotel" (if condition a is true) or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false
