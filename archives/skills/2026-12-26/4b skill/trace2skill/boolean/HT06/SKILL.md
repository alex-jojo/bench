# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c → d → e → f. Use the first true condition.
2. Verify arrival time meets 22:00 cutoff for d (arrival at or after 22:00 on check-in date).
3. Confirm guest count satisfies f (≥2 people).
4. Map each condition to its specific hotel option. Default to 'Songting Hotel' if all are false.

## Company Evidence
Use the observations recorded for this company to guide the choice.

List the six facts:
- a: Meeting starts before 09:00 on day after check-in (08:59 is true, 09:00/09:10 false)
- b: Final intercity leg is a train (not bus/flight/car)
- c: Booking covers ≥3 consecutive nights
- d: Arrival at or after 22:00 on check-in date
- e: Lead guest's first visit to destination
- f: ≥2 people on trip
Check each condition's facts strictly as defined. For condition b, confirm train arrival type.

## References
Consult a linked note when its description applies to the trip.


## References

Consult [condition-details.md](references/condition-details.md) for detailed condition explanations.

## File references/condition-details.md

## Condition Details
- **a**: Meeting starts strictly before 09:00 on the morning after check-in.
- **b**: Final intercity leg is train (not bus, flight, or car).
- **c**: Booking covers at least three consecutive nights.
- **d**: Arrival at or after 22:00 on check-in date.
- **e**: Lead guest's first visit.
- **f**: At least two people on trip.

