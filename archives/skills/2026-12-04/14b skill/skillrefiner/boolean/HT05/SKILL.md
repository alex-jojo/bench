---
name: hotel-booking
description: Choose a hotel for a company business trip based on strict condition evaluation order and explicit mappings.

## Booking Procedure
1. Evaluate conditions in this strict sequence: a → b → c → d → e → f.
2. Select the hotel corresponding to the first true condition encountered.
3. If all conditions are false, use the default hotel.

## Condition-to-Hotel Mapping
- **a = true** (meeting starts before 09:00 the day after check-in): Qinglan Hotel
- **b = true** (train arrival as final intercity leg): Yunbo Hotel
- **c = true** (at least three consecutive nights): Hechuan Hotel
- **d = true** (arrival ≥22:00 on check-in date): Yunbo Hotel
- **e = true** (first visit to destination) AND **a = false**: Qinglan Hotel
- **f = true** (≥2 people on trip) AND **e = false**: Songting Hotel
- **Default**: Songting Hotel

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.
---