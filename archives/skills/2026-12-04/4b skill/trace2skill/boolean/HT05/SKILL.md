# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Read all six facts from the trip
2. Apply conditions in order: a → b → c → d → e → f
3. Use first true condition's hotel (Yunbo for b, Hechuan for c, Songting for default)
4. Double-check arrival time against 22:00 cutoff (d condition) and three-night stay (c condition)
5. Confirm first visit status (e) if applicable

## Company Evidence
Use the observations recorded for this company to guide the choice.

List the six facts:
a = Meeting starts before 09:00 (08:59 is true)
b = Final intercity leg is a train (not coach, flight, or car)
c = Booking covers 3+ nights
d = Arrival at or after 22:00 on check-in date
e = First visit to destination
f = At least two people on trip

Evaluate conditions in order: a → b → c → d → e → f. Apply the first true condition's hotel rule. For condition b, confirm the lead guest's final intercity leg is a train. Use condition-evidence.md for detailed logic.

## References
Consult a linked note when its description applies to the trip.


## References

Consult condition-evidence.md for condition explanations and [train-arrival.md](references/train-arrival.md) for train-specific logic.

## File references/train-arrival.md

## train-arrival
Condition b applies when the lead guest's final intercity leg is a train. This triggers the hotel selection rule based on train arrival timing and other factors. Use this reference to confirm train-specific logic.

