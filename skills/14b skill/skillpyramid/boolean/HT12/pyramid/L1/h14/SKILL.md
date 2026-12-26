---
name: HT-ht12-h14
description: |
  Select hotel based on 3-night stay (c), late arrival (d), and first visit (e) conditions using shared evaluation logic.
---

# Hotel Selection for 3-Night Stay with Late Arrival and First Visit

## Purpose
Apply specific condition logic (3-night stay, late arrival, first visit) to hotel selection using the shared evaluation framework.

## When to Use
When a trip involves a 3-night stay (c), arrival after 22:00 (d), and first visit to the destination (e), with no meeting before 09:00 (a), non-train final leg (b), and solo travel (f).

## Inputs / Expected Context
- A business trip itinerary where:
  - Booking covers 3+ consecutive nights (c: true)
  - Hotel arrival is at or after 22:00 on check-in date (d: true)
  - Lead guest is visiting the destination for the first time (e: true)
  - Meeting occurs at 09:30 (a: false)
  - Final leg is a flight (b: false)
  - Only lead guest is traveling (f: false)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: condition sequence a→b→c→d→e→f | provides: hotel selection]
2. Pass the specific context to the shared evaluation logic:
   - a (meeting <09:00) = false
   - b (train final leg) = false
   - c (3+ nights) = true
   - d (arrival ≥22:00) = true
   - e (first visit) = true
   - f (≥2 people) = false
3. The shared logic will prioritize condition c (3-night stay) as the first true condition and select the associated hotel.

## Verification
- Confirm that the shared evaluation logic is triggered with the correct condition values.
- Validate that the first true condition is c (3-night stay), leading to the associated hotel mapping.
- Ensure Qinglan Hotel is only used as a fallback when all conditions are false.

## Constraints / Guardrails
- This skill assumes the specific context of c, d, and e being true.
- The shared evaluation logic must not be modified or bypassed.
- The default hotel (Qinglan) is only used when all conditions are false, which should not occur in this context.

## Output
The hotel selected based on the shared evaluation logic, prioritizing the 3-night stay condition (c).
