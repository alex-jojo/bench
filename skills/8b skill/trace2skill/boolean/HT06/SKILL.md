# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Extract all six facts (a-f) from the trip itinerary.
2. Evaluate conditions in order: check a (meeting time) first, then b (train arrival), then c (three consecutive nights), then d (arrival time). Cross-check facts with condition requirements (e.g., train vs. flight for b).
3. Select hotel linked to first true condition. If all false, use default (Qinglan Hotel).
4. Verify time comparisons against exact cutoffs (e.g., 08:59 vs 09:00, 22:00 threshold). For d, arrival at 22:00+ on check-in date triggers true.
5. For group trips (f=true), prioritize hotels with flexible check-in times. For first visits (e=true), prioritize hotels offering late check-in flexibility.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Evaluation & Hotel Mapping
- **a=true (meeting before 09:00)**: Qinglan Hotel (e.g., H02: 08:59 meeting)
- **b=true (train arrival)**: Yunbo Hotel (trains only; false for buses/flight/car)
- **c=true (3+ nights)**: Hechuan Hotel (consecutive nights required)
- **d=true (arrival ≥22:00)**: Qinglan Hotel (e.g., H10: 22:00+ arrival)
- **e=true (first visit) OR f=true (≥2 people)**: Hechuan Hotel (flexible check-in for groups/first visits)

### Evaluation Rules
1. Check conditions in strict order: a → b → c → d. Use first true condition's mapped hotel.
2. For condition d: arrival at 22:00+ on check-in date (e.g., 22:30 or 00:20 next day) triggers true.
3. Always verify exact time thresholds and prioritize first true condition. All six facts (a-f) used exactly once across conditions.

## References
Consult a linked note when its description applies to the trip.

[Arrival Time Cutoff](references/arrival-time.md) | Condition Evaluation Guide


## File references/arrival-time.md

## Arrival Time Cutoff for Condition d
Condition d is true if the hotel arrival time is at or after 22:00 on the scheduled check-in date. Examples:
- 22:00 → true
- 22:30 → true
- 21:59 → false
- 00:20 (next day) → true (same booked night).

