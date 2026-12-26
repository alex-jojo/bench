# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c. Use first true condition; if all false, use default.
2. For condition a: Meeting time must be strictly before 09:00 (e.g., 08:59 = true, 09:00+ = false).
3. For condition d: Arrival time must be at or after 22:00 on check-in date (e.g., 22:00 = true, 21:59 = false).
4. For condition b: Confirm intercity leg is train-only (high-speed or conventional); flights, buses, or cars = b=false.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Success Cases
- **Condition a (H01/H16)**: 08:20/08:30 meeting triggered Songting Hotel (a = true).
- **Train arrival (H04/H18)**: High-speed train arrival set b = true, overriding other conditions.
- **Three-night stay (H19)**: Booked nights ≥3 selected Hechuan Hotel.
- **Default (H21)**: All conditions false → default to Qinglan Hotel.

### Condition Mapping
- a = Qinglan Hotel
- b = Songting Hotel
- c = Hechuan Hotel
- d = Yunbo Hotel
- Default = Qinglan Hotel

## References
Consult a linked note when its description applies to the trip.

See [Arrival Conditions](references/arrival-conditions.md) for intercity leg classification and [Condition Mapping](references/condition-mapping.md) for hotel associations.


## File references/arrival-conditions.md

### Arrival Conditions
- **Train** (high-speed or conventional) = condition b = true
- **Coach/flight/car** = condition b = false
- Always use the lead guest's *final* intercity leg, ignoring local transfers

#### Example:
If the lead guest arrives by train at 20:30, condition b = true regardless of arrival time.

## File references/condition-mapping.md

### Condition-Option Mapping
- **Condition a** (meeting before 09:00) → Qinglan Hotel
- **Condition b** (train arrival) → Songting Hotel
- **Condition c** (≥3 consecutive nights) → Hechuan Hotel
- **Condition d** (arrival ≥22:00) → Yunbo Hotel
- **Default** → Qinglan Hotel

