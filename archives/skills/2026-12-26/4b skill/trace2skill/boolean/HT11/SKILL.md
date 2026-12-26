# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Check arrival time: Ensure local hotel arrival is at or after 22:00 on check-in date (condition d).
2. Confirm meeting time: Ensure meeting starts strictly before 09:00 on morning after check-in (condition a).
3. Validate group size: Confirm at least two people are on the trip (condition f).
4. Apply conditions in order: Use first true condition; default if all false.

## Company Evidence
1. Evaluate conditions in strict order: a → b → c → d. Use the first true condition.
2. For condition d: Confirm arrival is at or after 22:00 on check-in date.
3. For condition b: Apply only if final intercity leg is a train (not bus, flight, or car).
4. For condition f: Verify at least two travelers are on the trip.
5. Map conditions to hotels: a → Qinglan, c → Hechuan, default → Songting.

## References
Consult a linked note when its description applies to the trip.

[Condition Details](references/condition-explanation.md) for precise evaluation of arrival time, meeting time, and group size requirements.


## File references/condition-explanation.md

### Condition Explanation
- **d (Arrival Time)**: Arrival must be at or after 22:00 on check-in date. Example: 22:00 is valid, 20:30 is invalid.
- **a (Meeting Time)**: Meeting must start before 09:00 on morning after check-in. Example: 08:59 is valid, 09:00 is invalid.
- **f (Group Size)**: At least two people required. Single traveler invalidates this condition.

