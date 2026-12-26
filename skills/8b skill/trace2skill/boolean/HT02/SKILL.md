# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c. Use the first true condition to select the hotel.
2. Map conditions to hotels explicitly:
   - **Condition a** (meeting before 09:00) → Songting Hotel
   - **Condition b** (train arrival) → Yunbo Hotel
   - **Condition c** (3+ consecutive nights) → Hechuan Hotel
3. If all false, select default: Qinglan Hotel.
4. Follow syntax rules: one positive fact, or combinations with AND/OR, or nested logic (X AND (Y OR Z)).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Key Rules
- **Condition a**: Meeting strictly before 09:00 (e.g., 08:59 = true; 09:00 = false). Example: H01 (08:30) selects Songting Hotel; H09 (08:59) selects Qinglan Hotel.
- **Condition b**: Train arrival (high-speed/conventional) = true; flight/bus/car = false. Example: H14 (train) selects Hechuan Hotel.
- **Condition c**: At least three consecutive nights booked. Example: H03 (3 nights) selects Hechuan Hotel.
- **Condition d**: Arrival ≥22:00 on check-in date = true (e.g., 22:00 or 00:20 next day). Prioritize Qinglan Hotel if true.
- **Default**: Qinglan Hotel if all conditions false (e.g., H12).

## References
Consult a linked note when its description applies to the trip.

[Condition Mapping](references/condition-evaluation.md) - Explicit hotel assignment for each condition and default.


## File references/condition-evaluation.md

## Condition Evaluation
- a=true → Songting Hotel
- b=true → Yunbo Hotel
- c=true → Hechuan Hotel
- Default → Qinglan Hotel
- Always check arrival time cutoffs (d) before final selection.

