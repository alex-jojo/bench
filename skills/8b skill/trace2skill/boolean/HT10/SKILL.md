---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions **a → b → c** in strict order. Use the first true condition's mapped hotel.
2. Verify each condition uses exactly one fact from the trip (e.g., arrival time for d, transport type for b).
3. If all conditions fail, select the default hotel per the provided mapping.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Evaluation
Evaluate in strict order: **a → b → c**. For time thresholds:
- **Condition a**: Meeting strictly before 09:00 (e.g., 08:59 = true, 09:00+ = false)
- **Condition d**: Arrival at/after 22:00 (e.g., 22:00 or 00:20 next day = true)

### Intercity Leg Check
Verify lead guest's final leg: **train** (including high-speed) = b=true; **bus/flight/car** = b=false

### Condition-Hotel Mapping
- **a** (meeting before 09:00): Qinglan Hotel
- **b** (train arrival): Yunbo Hotel
- **c** (3+ consecutive nights): Hechuan Hotel
- **Default**: Songting Hotel

### Priority Rules
1. Always check intercity leg type and arrival time (d) first
2. Use first true condition from a→b→c
3. Validate default only when all conditions are false
4. Each fact (a, b, c, d, e, f) appears exactly once across conditions

## References
Consult a linked note when its description applies to the trip.
