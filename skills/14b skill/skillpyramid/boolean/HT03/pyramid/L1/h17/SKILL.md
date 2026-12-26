---
name: HT-ht03-h17
description: |
  Maps condition a (early meeting) to Songting Hotel via shared evaluation logic.
---

# Hotel Selection for Early Meeting Condition

## Purpose
Determine the correct hotel when condition a (early meeting) is true, using shared evaluation logic to map conditions to hotel selections.

## When to Use
When the lead guest's first meeting starts before 09:00 (condition a is true), requiring Songting Hotel as the correct choice through shared evaluation.

## Inputs / Expected Context
- Business trip itinerary with confirmed value for condition a.
- Access to the shared condition-evaluation-for-hotel-selection logic.

## Workflow
1. [reuse skill: condition-evaluation-for-hotel-selection | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]
2. Confirm that the shared evaluation process identifies condition a as true and maps it to Songting Hotel.

## Verification
- Confirm the shared evaluation process returns Songting Hotel when condition a is true.
- Ensure no other conditions override condition a in the evaluation sequence.

## Constraints / Guardrails
- Must not hardcode hotel mappings; rely entirely on shared evaluation logic.
- Default fallback must only apply when all conditions a-f are false.

## Output
Songting Hotel, selected via shared evaluation when condition a is true.
