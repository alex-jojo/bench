# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

Evaluate conditions a→b→c→d→e→f in strict order. Use first true condition. For a: meeting must start before 09:00 (08:59 valid). For b: train = true, bus/flight/car = false. For c: check-in date + 3 nights ≥ arrival date. For d: arrival ≥22:00 on check-in date. Default: ensure e (first visit) and f (≥2 people) apply.

## Company Evidence
Use the observations recorded for this company to guide the choice.

a = Meeting starts before 09:00 on day after check-in (08:59 is true)
b = Final intercity leg is train (not bus/flight/car)
c = Booking covers ≥3 nights
d = Arrival at or after 22:00 on check-in date
e = First visit to destination
f = ≥2 people on trip

## References
Consult a linked note when its description applies to the trip.


## File references

```markdown
# Condition Evaluation Guide

## Condition a (Meeting Time)
- Valid if meeting starts before 09:00 on the morning after check-in (08:59 is valid, 09:00 invalid).

## Condition b (Train Verification)
- True if lead guest's final intercity leg is a train (high-speed/train), false for bus, flight, or car.

## Condition d (Arrival Cutoff)
- True if arrival is at or after 22:00 on check-in date (or later the next day).

## Default Conditions
- Check arrival time (d), first visit (e), and group size (f) ≥2 if all a, b, c are false.
```

