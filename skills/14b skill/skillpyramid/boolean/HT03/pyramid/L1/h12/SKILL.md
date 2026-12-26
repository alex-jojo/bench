---
name: HT-ht03-h12
description: |
  Selects Hechuan Hotel when booking covers three consecutive nights (c) AND local hotel arrival is at or after 22:00 on check-in date (d), with other conditions (a, b, e, f) being false.
---

# Hotel Selection for Consecutive Nights and Late Arrival

## Purpose
Map the condition combination (c AND d) to Hechuan Hotel using the shared condition evaluation logic.

## When to Use
When the booking covers three consecutive nights (c = true) AND arrival is at or after 22:00 on check-in date (d = true), with other conditions (a, b, e, f) being false.

## Inputs / Expected Context
- A business trip itinerary with confirmed values for conditions a-f
- Explicit confirmation that c = true and d = true
- Verification that conditions a, b, e, f are false

## Workflow
1. [reuse skill: condition-evaluation-for-hotel-selection | when: conditions a-f evaluation | provides: ordered condition check with fallback]
2. Confirm that conditions a, b, e, f are false
3. Verify that c (three consecutive nights) and d (arrival ≥22:00) are both true
4. Map the first true condition pair (c AND d) to Hechuan Hotel

## Verification
- Confirm evaluation followed a → b → c → d → e → f order
- Verify c and d were true while a, b, e, f were false
- Ensure Hechuan Hotel was selected as the first applicable condition mapping

## Constraints / Guardrails
- Only applicable when c and d are explicitly true
- Requires explicit confirmation of false values for a, b, e, f
- Must follow the strict evaluation order defined in the shared skill

## Output
Hechuan Hotel selected based on c AND d condition mapping
