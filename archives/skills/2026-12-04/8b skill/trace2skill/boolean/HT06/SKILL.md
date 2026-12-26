# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Extract all six condition facts (a-f) from the trip itinerary.
2. Evaluate conditions in order: first check if a (meeting before 09:00) is true, then b (train arrival), then c (three consecutive nights).
3. Select the hotel corresponding to the first true condition. If all are false, use the default.
4. Apply condition syntax strictly: use one positive fact, or combinations like X AND (Y OR Z).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Facts
a = Meeting before 09:00 AM next day
b = Train arrival (not coach/flight/car)
c = Three+ consecutive nights
d = Arrival at/after 22:00 on check-in date
e = First visit
f = Group trip (≥2 people)

### Evaluation Order
Check **a → b → c** in sequence. Use the first true condition. If all false, use the default. This workflow aligns with successful patterns in instances H02 and H07.

## References
Consult a linked note when its description applies to the trip.

[Arrival Time Cutoff](references/arrival-time.md)
Guidance for evaluating condition d's 22:00 cutoff with exact minute precision.

- [Condition Evaluation](references/condition-evaluation.md)


## File references/arrival-time.md

## Arrival Time Evaluation
- **Cutoff Rule**: Arrival at 22:00 or later on the check-in date triggers condition d (true).
- **Parsing Guidance**: Treat times like 21:59 as false, 22:00+ as true. Use 24-hour format strictly.

## File references/condition-evaluation.md

## Condition Evaluation Protocol
1. **Condition a**: Check if a meeting starts strictly before 09:00 on the morning after check-in (e.g., 08:59 is true, 09:00 is false).
2. **Condition b**: Confirm the lead guest's final intercity leg type: trains (high-speed or conventional) = true; coaches, flights, or taxis = false.
3. **Condition c**: Verify the booking covers at least three consecutive nights.
4. **Default**: If all conditions fail, use the hotel with highest priority based on unmet facts (e.g., d + e + f → Qinglan Hotel).

Default Mapping:
- **d (arrival ≥22:00) + e (first visit) + f (≥2 people)** → Qinglan Hotel
- **d (arrival ≥22:00) + f (≥2 people)** → Hechuan Hotel
- **d (arrival ≥22:00)** → Yunbo Hotel
- **All false** → Songting Hotel

