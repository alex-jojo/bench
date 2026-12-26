# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Check condition a first**: Verify meeting time is strictly before 09:00 (e.g., 08:30 → true). Use this to trigger earliest check-in alignment.
2. **Validate arrival method for b**: Confirm lead guest arrived via train (conventional/high-speed) - this overrides other factors.
3. **Evaluate condition c**: Count nights explicitly (e.g., two nights = false).
4. **Check condition d precisely**: Compare arrival time to 22:00 cutoff exactly (e.g., 20:30 → false; 22:00 → true).
5. **Prioritize first-visit status (e)**: If true, apply corresponding hotel selection before default options.
6. **Follow condition order**: a → b → c. Use first true condition. Ensure each of a-f appears exactly once in conditions.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Key Facts
- **a**: Meeting starts strictly before 09:00 (e.g., 08:59 is true; 09:00 false)
- **b**: Train arrival (true for trains; false for bus/flight/car)
- **c**: Booking covers ≥3 consecutive nights
- **d**: Arrival ≥22:00 on check-in date (e.g., 22:00 true; 20:30 false)
- **e**: Lead guest's first visit
- **f**: ≥2 people on trip

### Condition-Hotel Mapping
- **Condition a** → Qinglan Hotel
- **Condition b** → Yunbo Hotel
- **Condition c** → Hechuan Hotel
- **Condition d** → Songting Hotel
- **Condition e** → Yunbo Hotel
- **Condition f** → Hechuan Hotel

### Evaluation Order
Check **a**, then **b**, then **c**. First true condition selects hotel. If all false, use default. Each fact is used exactly once across conditions.

## References
Consult a linked note when its description applies to the trip.

[Condition Syntax Guide](references/condition-evaluation.md) - Detailed rules for parsing a, b, c, d, e, f facts and their logical combinations.


## File references/condition-evaluation.md

## Condition Evaluation Rules
1. **Condition a**: Any meeting at 08:59 (true) or 09:00+ (false) on day after check-in.
2. **Condition b**: True only for train arrivals (high-speed or conventional); false for coach/flight/car.
3. **Condition c**: Booking covers ≥3 consecutive nights.
4. **Condition d**: Arrival ≥22:00 on check-in date (e.g., 22:00 or 00:20 next day).
5. **Condition e**: Lead guest's first visit to destination.
6. **Condition f**: ≥2 people on trip including lead guest.
Default: No qualifying condition met.

