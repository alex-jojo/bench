# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions a-f in strict order: a → b → c → d → e → f. Use first true condition.
2. Check all six facts: a, b, c, d, e, f (each used exactly once).
3. Apply condition-specific rules:
   - a: Meeting before 09:00 (08:59 is true)
   - b: Train arrival (not bus/flight/car)
   - c: 3+ consecutive nights
   - d: Arrival ≥22:00 on check-in date
   - e: First-time visit
   - f: ≥2 travelers
4. Default to Qinglan Hotel if all conditions false.

## Company Evidence
Use the observations recorded for this company to guide the choice.

Verify all six facts:
a. Meeting before 09:00 (08:59 is true)
b. Final intercity leg by train (not bus/flight/car)
c. Booking covers ≥3 consecutive nights
d. Arrival at ≥22:00 on check-in date
e. Lead guest's first visit to destination
f. ≥2 travelers on trip

## References
Consult a linked note when its description applies to the trip.

[Condition Explanations](references/conditions.md) Arrival Time Rules First Visit Criteria


## File references/conditions.md

## Conditions Explanation

**a**: Meeting starts before 09:00 on day after check-in. 08:59 is valid, 09:00 invalid.
**b**: Use train as final intercity leg (not bus/flight/car). Ignore local transfers.
**c**: Booking must cover ≥3 consecutive nights.
**d**: Arrival must be at or after 22:00 on check-in date.
**e**: Lead guest's first visit to destination.
**f**: At least two people on trip.

Use first true condition in order. Default: Qinglan Hotel.

