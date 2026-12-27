---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c → d → e → f. Use first true condition.
2. Check:
   - a: Meeting starts before 09:00 on check-in day (08:59 is true)
   - b: Final intercity leg is a train (not bus, flight, or car)
   - c: Booking covers ≥3 nights
   - d: Arrival ≥22:00 on check-in date
   - e: Lead guest's first visit
   - f: ≥2 travelers
3. Apply hotel rule for first true condition; use default (Qinglan Hotel) if none match.

## Company Evidence
Use the observations recorded for this company to guide the choice.

List the six facts:
- a: Meeting before 09:00 (08:59 is true)
- b: Final intercity leg is train (not bus, flight, car)
- c: Booking ≥3 nights
- d: Arrival ≥22:00 on check-in date
- e: Lead guest's first visit
- f: ≥2 travelers

Evaluate in order: a → b → c → d → e → f. Use first true condition. Default: Qinglan Hotel (based on e, f, and d).

## References
Consult a linked note when its description applies to the trip.
