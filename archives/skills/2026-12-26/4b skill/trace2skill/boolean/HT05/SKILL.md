# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in order: a → b → c → d → e → f. Use first true condition.
2. For condition b: Prioritize train arrivals (not bus/flight/car).
3. If condition c applies (3+ nights), select Hechuan Hotel.
4. Check condition d: Arrival at or after 22:00 on check-in date.
5. Ensure selected hotel strictly aligns with the first true condition's criteria.
6. If all false, default to Qinglan Hotel.

## Company Evidence
Use the observations recorded for this company to guide the choice.

List the six facts:
- a: Meeting starts before 09:00 on day after check-in (08:59 is true)
- b: Final intercity leg is train (not bus/flight/car)
- c: Booking covers three+ consecutive nights
- d: Arrival at or after 22:00 on check-in date
- e: Lead guest's first visit to city
- f: At least two people on trip

Check if the lead guest's final intercity leg is a train (condition b applies). Ensure condition c maps to Hechuan Hotel. Verify arrival time against 22:00 cutoff for condition d.

## References
Consult a linked note when its description applies to the trip.


## References

[Condition Explanation](references/condition-evidence.md) - Detailed breakdown of condition logic and cutoff times

## File references/condition-evidence.md

## Condition Evidence

### a: Meeting Time
- True if meeting starts before 09:00 on the morning after check-in (08:59 is true)
- False if meeting starts at 09:00 or later

### d: Arrival Cutoff
- True if arrival is at or after 22:00 on check-in date
- False if arrival is before 22:00 (e.g., 21:59)

### e: First Visit
- True if this is the lead guest's first visit to the destination
- False if they've visited before

