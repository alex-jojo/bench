---
name: HT-ht08-h12
description: |
  Selects hotel based on condition c (three consecutive nights) using shared evaluation logic
---

# Hotel Selection for Three-Night Stays

## Purpose
Selects the appropriate hotel when the booking covers at least three consecutive nights (condition `c = true`), using the standardized condition evaluation process.

## When to Use
- When the trip includes three consecutive nights
- When condition `c` is the first true condition in the evaluation sequence
- When the lead guest's trip satisfies `c = true`

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Booking duration (confirmed to be three consecutive nights)
- Lead guest's visit history (condition e)
- Intercity transportation type (condition b)
- Meeting schedule (condition a)

## Workflow
1. Verify that the booking covers at least three consecutive nights (`c = true`)
2. [reuse skill: condition-evaluation-workflow | when: `c = true` | provides: condition-based hotel selection]
3. Apply the hotel selected by the condition-evaluation-workflow for `c = true`
4. If `c` is the first true condition, use its associated hotel (not Qinglan Hotel)

## Verification
- Confirm `c = true` is the first true condition
- Validate the hotel selection matches the result from condition-evaluation-workflow
- Ensure Qinglan Hotel is excluded for this condition

## Constraints / Guardrails
- Only applicable when `c = true` is the first true condition
- Relies on condition-evaluation-workflow for condition ordering and fallback
- Does not handle hotel-specific mappings directly
- Assumes `c = true` is mutually exclusive with earlier conditions (a/b)

## Output
- Hotel selected based on `c = true` condition (not Qinglan Hotel)
