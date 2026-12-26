---
name: hotel-selection-protocol
description: |
  Evaluate conditions a-f in sequence to select a hotel, using the first true condition or a default if all are false
---

# Hotel Selection Protocol

## Purpose
Define the procedural framework for selecting a hotel based on ordered evaluation of six conditions (a-f), where the first true condition determines the choice, and a default applies if all conditions are false.

## When to Use
When evaluating hotel choices for business trips with structured condition checks (a-f) that must be evaluated in sequence.

## Inputs / Expected Context
- Six boolean conditions (a-f) derived from trip details: 
  - a: Meeting starts before 09:00 on morning after check-in
  - b: Final intercity leg is a train
  - c: Stay includes ≥3 consecutive nights
  - d: Arrival at or after 22:00 on check-in date
  - e: First visit to destination
  - f: ≥2 travelers
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Default hotel selection rule

## Workflow
1. Evaluate conditions in strict order (a → f)
2. For each condition:
   - Check if it is true based on trip data
   - If true, select the hotel associated with that condition
   - Stop evaluation after the first true condition
3. If all conditions are false:
   - Apply the predefined default hotel selection

## Verification
- Confirm the first true condition was correctly identified
- Validate that no higher-priority condition was overlooked
- Ensure default hotel is used only when all conditions are explicitly false

## Constraints / Guardrails
- Condition evaluation order is fixed (a → f)
- No condition can override a previously evaluated true condition
- Default hotel mapping requires explicit definition
- Hotel-to-condition mappings remain unresolved and require further data

## Output
A hotel selection decision based on the first true condition (a-f) or the default rule when all conditions are false.
