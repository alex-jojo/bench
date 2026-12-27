# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in order: a → b → c → d → e → f. Use the first true condition.
2. For each condition:
   - a: Check meeting time against check-in day (08:59 is true, 09:00 is false)
   - b: Confirm final transport is train (not bus/flight/car)
   - c: Verify nights ≥3
   - d: Check arrival time ≥22:00
   - e: Confirm first visit to destination
   - f: Ensure group size ≥2
3. If all false, use default hotel (Qinglan Hotel)

## Company Evidence
a = Meeting starts before 09:00 on day after check-in
b = Final intercity leg is train (not bus/flight/car)
c = Booking covers 3+ nights
d = Arrival at or after 22:00 on check-in date
e = First visit to destination
f = At least 2 people on trip

## References
Consult a linked note when its description applies to the trip.


## References

Consult [condition-checking.md](references/condition-checking.md) for detailed steps on evaluating hotel selection criteria.

## File references/condition-checking.md

## Condition Checking Guide

### Condition a (Meeting Time)
- True if meeting starts before 09:00 on the morning after check-in (08:59 is valid). 09:00 and 09:10 are false.

### Condition b (Intercity Transport)
- True for train travel (high-speed or conventional). False for bus, flight, or car.

### Condition c (Trip Duration)
- True if booking covers at least 3 consecutive nights.

### Condition d (Arrival Time)
- True if arrival is at or after 22:00 on check-in date. False otherwise.

### Condition e (First Visit)
- True if lead guest is visiting the city for the first time.

### Condition f (Trip Size)
- True if at least 2 people are on the trip.

