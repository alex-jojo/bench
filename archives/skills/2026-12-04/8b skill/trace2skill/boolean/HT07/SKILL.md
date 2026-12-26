# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions **a → b → c** in strict order. Select the hotel corresponding to the first true condition. 2. For **a**: Confirm a meeting starts strictly before 09:00 on the day after check-in (e.g., 08:59 = true). 3. For **b**: Verify the lead guest’s final intercity leg is a **train** (true) or other (false). 4. For **c**: Ensure the booking covers **at least three consecutive nights**. 5. If all conditions are false, use the default option (Songting Hotel).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Facts
a = Meeting starts strictly before 09:00 AM next day (08:59 is true)
b = Train arrival (true) vs intercity coach/flight/car (false)
c = Booking covers ≥3 consecutive nights
d = Arrival ≥22:00 on check-in date (true) vs earlier (false)
e = Lead guest's first visit
f = Trip has ≥2 people

### Condition Mapping
Each condition maps to one of four hotels via priority order: a → b → c → d → e → f. Evaluate in this sequence, selecting the first true condition. If all false, use the default option.

## References
Consult a linked note when its description applies to the trip.

- [time-conditions](references/time-conditions.md)


## References

[references/condition-mapping.md](references/condition-mapping.md)
  *When verifying condition-hotel alignment, consult this file for explicit mappings between conditions and hotel options.*

## File references/condition-mapping.md

### Condition-Hotel Mapping
- **Condition a** (meeting before 09:00): Qinglan Hotel
- **Condition b** (train arrival): Yunbo Hotel
- **Condition c** (3+ nights): Hechuan Hotel
- **Condition d** (arrival ≥22:00): Songting Hotel
- **Condition e** (first visit): Yunbo Hotel
- **Condition f** (≥2 people): Hechuan Hotel
- **Default**: Songting Hotel

Always cross-check this mapping when a condition is true.

## File references/time-conditions.md

## Time Condition Guidance
- **Condition a**: Meeting start time < 09:00 (e.g., 08:59 = true, 09:00 = false)
- **Condition d**: Arrival time ≥22:00 on check-in date (e.g., 21:59 = false, 22:00 = true)
- Always use local time and compare to exact cutoffs.

