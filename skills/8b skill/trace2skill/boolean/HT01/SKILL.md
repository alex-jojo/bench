# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Evaluate conditions in strict order**: a (meeting before 09:00) → b (train arrival) → c (≥3 nights). Select hotel mapped to the first true condition.
2. **Time thresholds**: a=true for 08:59, d=true for ≥22:00 arrival.
3. **Default**: Use Songting Hotel if all conditions false.
4. **Verify**: Check intercity transport type (train=true), arrival time, and traveler count (≥2).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Success Patterns
- **H14**: Qinglan Hotel (default when e=true)
- **H16**: Yunbo Hotel (b=true for train arrival)
- **H18**: Qinglan Hotel (b=true override)
- **H19**: Qinglan Hotel (a=true for 08:30 meeting)
- **H20**: Hechuan Hotel (c=true for 3-night stay)

### Condition Mapping
- a → Qinglan Hotel
- b → Yunbo Hotel
- c → Hechuan Hotel
- Default → Songting Hotel

### Fact Usage
Each of the six facts (a-f) is used exactly once across conditions.

## References
Consult a linked note when its description applies to the trip.

[Condition Logic](references/condition-logic.md) - Detailed rules for a-f, including train arrival priority and default selection


## File references/condition-logic.md

## Condition Logic

1. **Condition a**: Meeting starts strictly before 09:00 (e.g., 08:59 is true).
2. **Condition b**: Lead guest arrives via train (high-speed or conventional) = true; coach/flight/car = false.
3. **Condition c**: Booking covers ≥3 consecutive nights.
4. **Default**: Songting Hotel if all conditions fail.

Each fact (a-f) is used exactly once across conditions.

