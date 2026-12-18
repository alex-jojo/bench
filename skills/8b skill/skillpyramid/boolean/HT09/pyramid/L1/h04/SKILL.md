---
name: ht-ht09-h04
description: |
  Selects hotel using shared condition-to-hotel logic with first-true condition prioritization.
---

# Hotel Selection with Condition Priority

## Purpose
Selects a hotel by reusing shared condition evaluation logic with first-true condition prioritization.

## When to Use
When conditions a, b, c must be evaluated sequentially to determine a hotel selection, with fallback to default logic.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mappings for conditions a, b, c, and default (d)
- Lead guest's travel details (intercity leg, arrival time, visit status)

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a,b,c are evaluated | provides: hotel selection based on first true condition]
2. Return the hotel selected by the shared logic.

## Verification
Confirm the selected hotel matches the first true condition's mapping or the default logic from the shared skill.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order: a → b → c.
- Default logic is only used when all three conditions are false.
- Must be paired with condition-specific hotel mappings for accurate results.

## Output
The hotel selected based on the first true condition or default logic from the shared skill.
