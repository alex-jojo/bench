---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in order: a → b → c → d → e → f. Use first true condition.
2. For condition a: meeting starts before 09:00 on day after check-in (08:59 true).
3. For condition b: arrival by train (not bus/flight/car).
4. For condition c: booking covers ≥3 nights.
5. For condition d: arrival ≥22:00 on check-in date.
6. For condition e: first visit to destination.
7. For condition f: ≥2 people on trip.
8. If all false, default to 'Songting Hotel' as per success case.

## Company Evidence
Use the observations recorded for this company to guide the choice.

Evaluate conditions in order: a → b → c → d → e → f. For condition b: confirm final intercity leg is train. For condition d: verify arrival ≥22:00 on check-in date. Use first true condition; if all false, apply default (Songting Hotel).

Consult condition-evidence.md for detailed criteria on each condition.## References
Consult a linked note when its description applies to the trip.

Consult condition-evidence.md for detailed criteria on each condition.
