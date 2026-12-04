# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict sequence: a → b → c. If none are true, use the default.
2. For time-sensitive conditions (a and d), explicitly compare timestamps against thresholds (e.g., 08:59 for a, 22:00 for d) using exact values from the trip itinerary.
3. Classify intercity transport modes: trains (high-speed or conventional) trigger condition b; flights, cars, and buses do not.
4. Map each trip fact (e.g., meeting time, travel mode, group size) to the corresponding condition using documented rules.
5. Select the hotel based on the first true condition using the predefined condition-to-hotel mapping (see References).

## Company Evidence
Use the observations recorded for this company to guide the choice.

- Strict time thresholds: 08:59 satisfies a; 22:00 on check-in date satisfies d.
- Transport mode classification: Trains trigger b; other modes do not.
- Evaluation order discipline: Always check a → b → c → default.
- All trip facts must be cross-referenced with conditions (e.g., 'traveling alone' invalidates f, which is not a condition but a fact).
- Example: A meeting at 08:59 (true for a) and a 3-night booking (true for c) determined "Yunbo Hotel" as the correct choice.

## References
Consult a linked note when its description applies to the trip.

[Condition Evaluation Guidelines](references/condition-evidence.md): Detailed criteria for conditions a-c and default.
[Condition-Hotel Mapping Guide](references/mapping-guide.md): Explicit associations between conditions and hotel options.
[Condition Definitions](references/conditions.md): Detailed explanations of facts a-f and their application to conditions.


## File references/condition-evidence.md

```markdown
# Condition Evaluation Guidelines

## Time Thresholds
- **Condition a**: Meeting starts strictly before 09:00 (e.g., 08:59 = true; 09:00 = false).
- **Condition d**: Arrival at or after 22:00 on check-in date (e.g., 22:00 = true; 21:59 = false).

## Transport Mode (Condition b)
- Trains (high-speed or conventional) = true.
- Flights, cars, buses = false.

## Group Size (Fact f)
- Requires ≥2 people (including lead guest). 'Traveling alone' invalidates this fact.
```

## File references/conditions.md

```markdown
# Condition Definitions

## Fact a
Meeting starts strictly before 09:00 on the morning after check-in date (e.g., 08:59 is true).

## Fact b
Use lead guest's final intercity leg into destination city (true for trains, false for buses/flights/cars).

## Fact c
Booking covers ≥3 consecutive nights.

## Fact d
Arrival time ≥22:00 on check-in date (true for 22:00 or 00:20 next day).

## Fact e
Lead guest's first visit to destination city.

## Fact f
At least two people on the trip (including lead guest).
```

## File references/mapping-guide.md

```markdown
# Condition-Hotel Mapping Guide

## Evaluation Order
1. **Condition a**: Meeting starts before 09:00 → **Songting Hotel**.
2. **Condition b**: Train as final intercity leg → **Yunbo Hotel**.
3. **Condition c**: Booking covers ≥3 consecutive nights → **Hechuan Hotel**.
4. **Default**: If none of a, b, or c are true → **Qinglan Hotel**.
```

