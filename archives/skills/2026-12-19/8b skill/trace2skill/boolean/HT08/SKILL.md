# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Evaluate conditions in strict order**: a → b → c → default. Use first true condition; if all false, use default.
2. **Verify condition a**: Confirm meeting starts strictly before 09:00 (e.g., 08:59 = true, 09:00 = false).
3. **Evaluate condition b**: Check lead guest's final intercity leg (train = true, coach/flight/car = false). Ignore local transfers.
4. **Check condition c**: Ensure booking covers ≥3 consecutive nights.
5. **Validate arrival time (d)**: Arrival ≥22:00 on check-in date = true (e.g., 22:00 or 00:20 next day). Use [arrival-time-validation](references/arrival-time-validation.md) for precision.
6. **Confirm facts e/f**: Prioritize first visit (e) and group size ≥2 (f) before finalizing.

## Company Evidence
Use the observations recorded for this company to guide the choice.

Recorded facts:
a: Meeting time < 09:00
b: Train arrival (true)
c: 3+ consecutive nights
d: Arrival ≥22:00
e: First visit (true)
f: Group ≥2

Action sequence: Check a first (08:59 = true, 09:00 = false), then b (train = true, coach/flight/car = false), then c. If all false, use default. Cross-reference trip details with these facts. Use [arrival-time-validation](references/arrival-time-validation.md) for d-cutoff disputes.

## References
Consult a linked note when its description applies to the trip.

references/arrival-time-validation.md
  *Use this guide to resolve disputes about condition d's 22:00 cutoff and local arrival times.*


## File references/arrival-time-validation.md

## Arrival Time Validation
Compare local arrival times to 22:00 on the check-in date:
- **False** for 19:30, 20:40, 21:59
- **True** for 22:00 or 00:20 next day
Always use the lead guest's intercity leg arrival time (condition b) as the reference point.

