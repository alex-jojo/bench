---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in order: a → b → c → d → e → f. Use the first true condition. If none apply, apply default: check d (arrival time), e (first visit), and f (group size).
2. Verify all six facts against trip details: a (meeting time), b (train arrival), c (nights), d (arrival cutoff), e (first visit), f (group size).

## Company Evidence
Use the observations recorded for this company to guide the choice.

1. Evaluate conditions a→b→c→d→e→f in strict order. Apply the first true condition. For a: meeting starts before 09:00 on day after check-in (08:59 is true). For b: final intercity leg is train (not bus/flight/car). For c: booking covers ≥3 nights. For d: arrival ≥22:00 on check-in date. For e: first visit to city. For f: ≥2 people on trip. Use first true condition; default if all false.
2. Ensure all six facts (a-f) are applied exactly once across conditions. Example: If a is true, select Hechuan Hotel as in H08.

## References
Consult a linked note when its description applies to the trip.

references/condition-evaluation.md: Detailed explanations of condition evaluation rules, including arrival time cutoffs, train arrivals, and default logic.
references/condition-explained.md: Precise definitions of conditions a-f and fact application syntax (e.g., X AND (Y OR Z)).
