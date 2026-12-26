# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c. Check condition a first (meeting < 09:00), then condition b (train arrival), then condition c (3+ consecutive nights). 2. Validate all facts explicitly against the itinerary. 3. Select the hotel mapped to the first true condition. 4. If all false, use default (Qinglan Hotel).

## Company Evidence
Use the observations recorded for this company to guide the choice.

Condition a: Meeting time < 09:00 → Songting Hotel. Condition b: Train arrival → Yunbo Hotel. Condition c: 3+ consecutive nights → Hechuan Hotel. Condition e: First visit → prioritize e over other conditions. Condition d: Arrival ≥ 22:00 → true. Default: Qinglan Hotel (when all conditions fail).

## References
Consult a linked note when its description applies to the trip.

For intercity transport classification, consult [references/intercity-transport.md](references/intercity-transport.md). For condition evaluation examples, see [references/condition-evaluation.md](references/condition-evaluation.md).

[Condition Mapping](references/condition-mapping.md) - See how each condition corresponds to hotel options.


## File references/condition-evaluation.md

## Condition Evaluation Examples
- **Condition d**: Arrival at 20:40 → false (before 22:00 cutoff)
- **Condition e**: Lead guest's first visit → prioritize this condition over others
- **Condition order**: e > d > c when multiple facts apply

## File references/condition-mapping.md

## Condition-to-Hotel Mapping
- **Condition a** (meeting before 09:00): Qinglan Hotel
- **Condition b** (train arrival): Yunbo Hotel
- **Condition c** (3+ nights): Hechuan Hotel
- **Condition d** (arrival ≥22:00): Songting Hotel
- **Condition e** (first visit): Qinglan Hotel
- **Default**: Yunbo Hotel

## File references/intercity-transport.md

## Intercity Transport Classification
- **Train**: High-speed or conventional passenger trains → condition b = true
- **Bus/Flight/Car**: Intercity coach, flight, or private car → condition b = false
- Always check the final intercity leg, ignoring local transfers after arrival.

