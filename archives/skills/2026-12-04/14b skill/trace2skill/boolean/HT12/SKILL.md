# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Parse the trip itinerary for arrival time, meeting times, travel mode, and duration.
2. Evaluate three ordered conditions sequentially: (a AND f) → (b AND e) → (c AND d). Stop at the first true condition.
3. For (a AND f): Verify meeting starts strictly before 09:00 (a) and trip includes ≥2 people (f).
4. For (b AND e): Confirm final leg is a train (b) and this is the lead guest's first visit (e).
5. For (c AND d): Ensure booking covers ≥3 consecutive nights (c) and arrival is ≥22:00 on check-in date (d).
6. If all conditions are false, use the default hotel (Qinglan Hotel).

## Company Evidence
Use the observations recorded for this company to guide the choice.

- Six facts to evaluate:
  - a: Meeting starts <09:00 on morning after check-in
  - b: Final leg is train (not bus/car/flight)
  - c: ≥3 consecutive nights
  - d: Arrival ≥22:00 on check-in date
  - e: First visit to destination
  - f: ≥2 people on trip

- Condition mappings:
  - (a AND f) → Songting Hotel
  - (b AND e) → Yunbo Hotel
  - (c AND d) → Hechuan Hotel
  - Default → Qinglan Hotel

- Time thresholds:
  - a: 08:59 is true, 09:00 is false
  - d: 22:00 or 00:20 next day is true, 21:59 is false

- Success Pattern: Sequential evaluation selects the first true condition (e.g., (a AND f) triggered Songting Hotel in instance H20).

## References
Consult a linked note when its description applies to the trip.

[Condition-Hotel Mapping](references/condition-mapping.md): Explicit links between condition combinations and hotel selections.
[Time Comparison Logic](references/time-comparison.md): Rules for evaluating arrival/meeting time thresholds.


## File references/condition-mapping.md

## Condition-Hotel Mapping Rules

### Condition 1: (a AND f)
- **Hotel**: Songting Hotel
- **Applies when**: Meeting starts <09:00 **and** ≥2 people on trip.

### Condition 2: (b AND e)
- **Hotel**: Yunbo Hotel
- **Applies when**: Final leg is train **and** first visit to destination.

### Condition 3: (c AND d)
- **Hotel**: Hechuan Hotel
- **Applies when**: ≥3 consecutive nights **and** arrival ≥22:00 on check-in date.

### Default
- **Hotel**: Qinglan Hotel
- **Applies when**: None of the above conditions are met.

## File references/time-comparison.md

## Time Comparison Rules
### For Condition (a) (09:00 cutoff):
- 08:59 next morning → true
- 09:00 next morning → false
- 09:10 next morning → false

### For Condition (d) (22:00 cutoff):
- 21:59 on check-in date → false
- 22:00 on check-in date → true
- 00:20 on next day → true

