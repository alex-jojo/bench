# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a (meeting time + group size) → b (train arrival) → c (3+ nights) → default. Use the first true condition.
2. For condition a: Verify meeting starts <09:00 next morning AND ≥2 people (f). For condition b: Confirm final intercity transport is a train (not flight/bus). For condition c: Ensure ≥3 consecutive nights.
3. Apply exact time rules: Condition d (arrival ≥22:00 on check-in date) is evaluated only if a, b, c are false. Midnight-crossing arrivals (e.g., 00:20) count as true.
4. Map first true condition to hotel: a→Songting, b→Yunbo, c→Hechuan, default→Qinglan.
5. Recheck trip details (group size, first-visit status) before final selection. Track evaluation sequence to avoid premature conclusions.

## Company Evidence
Use the observations recorded for this company to guide the choice.

Key Definitions:
- a: Meeting starts <09:00 next morning AND ≥2 people (f). Example: 08:45 meeting with 3 attendees → true.
- b: Final intercity transport is a train (high-speed or conventional). Flights/buses → false.
- c: Booking includes ≥3 consecutive nights.
- d: Arrival ≥22:00 on check-in date (even 00:20 next day). Example: 21:59 → false, 22:00 → true.
- Default: Qinglan Hotel applies if a, b, c are all false.
- First-visit status (e) and group size (f) must be explicitly validated for all conditions.

## References
Consult a linked note when its description applies to the trip.

[Condition Evaluation Examples](references/evaluation-examples.md): Detailed scenarios for a, b, c, d.
[Condition Evaluation Order](references/evaluation-order.md): Steps to validate sequential checks and time thresholds.


## File references/evaluation-examples.md

# Condition Evaluation Examples
- **a true**: Meeting at 08:30 with 2 attendees → Songting Hotel.
- **b true**: Train arrival at 23:10 → Yunbo Hotel.
- **c true**: 4-night booking → Hechuan Hotel.
- **d true**: Arrival at 22:00 → Qinglan Hotel (if a, b, c are false).
- **Default**: All conditions false → Qinglan Hotel.

## File references/evaluation-order.md

# Condition Evaluation Order
1. Check **a** first: Meeting time and group size.
2. If false, check **b**: Train arrival type.
3. If false, check **c**: Minimum 3 nights.
4. If all false, apply **default** (Qinglan Hotel).
- Time comparisons: 22:00 is strict threshold (e.g., 21:59 → false, 22:00 → true).
- Transport: Only trains (not flights/buses) trigger **b**.

