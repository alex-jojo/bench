---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Check condition a: Is meeting start time <09:00 on day after check-in? (08:59 is true)
2. Check condition b: Is final intercity leg a train? (ignore coach/flight/car)
3. Check condition c: Are three+ nights booked?
4. If all false, apply default (d): Arrival at or after 22:00 on check-in date

Prioritize condition b for train arrivals as it is a key differentiator. Ensure each of the six facts (a-f) is used exactly once across the three conditions.

## Company Evidence
Use the observations recorded for this company to guide the choice.

1. List the six facts:
- a: Meeting starts before 09:00 on the morning after check-in (08:59 is true)
- b: Final intercity leg is a train (not coach, flight, or car)
- c: Booking covers at least three nights
- d: Arrival at or after 22:00 on check-in date
- e: Lead guest's first visit
- f: At least two people on trip

2. Evaluate conditions in strict order: a → b → c → d → e → f. Apply the first true condition's hotel. Use the default (d) if all are false.
3. For condition b: Trains trigger Yunbo Hotel; buses/planes/cars do not.
4. Verify arrival time against 22:00 cutoff and group size (f).

## References
Consult a linked note when its description applies to the trip.


## References

Consult transport-classification.md for intercity transport categorization.
See condition-mapping.md for logic between facts and hotel choices.
Use condition-evaluation.md for detailed prioritization rules.