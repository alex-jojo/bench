# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Evaluate conditions in strict sequence: a → b → c → d → e → f, selecting the first true condition.
2. For time-based conditions (a and d), explicitly compare against cutoffs (09:00 and 22:00) using 24-hour format.
3. For intercity travel mode (b), verify if the lead guest's final leg is a train (high-speed or conventional) only.
4. Validate all six facts (a-f) explicitly against trip details before applying conditions.
5. Refer to [Condition-to-Hotel Mapping](references/condition-mapping.md) for explicit rule-to-hotel associations.
6. If all conditions are false, use the default hotel.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- Always evaluate conditions in strict sequence (a → b → c → d → e → f) to avoid misprioritization
- Verify arrival time against 22:00 cutoff with exact comparisons (e.g., 22:00 is true, 21:59 is false)
- For intercity travel, explicitly confirm if the mode is a train (not bus, flight, or car) to determine condition b validity
- Example: If a meeting starts at 08:30 (strictly before 09:00), condition a is true
- Map conditions to hotels systematically using [Condition-to-Hotel Mapping](references/condition-mapping.md)

### Fact Validation Checklist
Verify these facts from the trip details:
- **a**: Meeting starts <09:00 next morning? (Check arrival date +1 day 09:00)
- **b**: Arrival by train (high-speed or conventional)?
- **c**: Booking covers ≥3 consecutive nights?
- **d**: Arrival ≥22:00 on check-in date? (22:00 same day or 00:20 next day)
- **e**: Lead guest's first visit? (Check travel history)
- **f**: ≥2 people? (Count attendees explicitly)

### Procedural Checks
- Strictly enforce 22:00 arrival cutoff (19:30 is false)
- Distinguish trains (trigger b) from local transfers (do not trigger b)
- Validate all true conditions before final selection

Condition mappings and examples:
- (d AND e) → Songting Hotel (arrival after 22:00 AND first visit)
- b = true → Yunbo Hotel (train arrival)
- (a AND b AND c) → Qinglan Hotel (meeting before 09:00, train arrival, ≥3 nights)
- (e AND d) → Songting Hotel (first visit + late arrival)
- (e AND b) → Songting Hotel (first visit + train arrival)
- (b AND d) → Songting Hotel (train arrival + late check-in)
- (e AND c) → Yunbo Hotel (first visit + ≥3 nights)
- f = true → Hechuan Hotel (group size ≥2)
- Default: Songting Hotel (if no conditions met)

## References
Consult a linked note when its description applies to the trip.

[Condition-to-Hotel Mapping](references/condition-mapping.md): Detailed rule associations for each condition and default.
[First Visit & Late Arrival Handling](references/first-visit-late-arrival.md): How to evaluate conditions e and d together


## File references/condition-mapping.md

# Condition-to-Hotel Mapping

Each true condition maps to a specific hotel:
- **Condition a**: Meeting before 09:00 → Songting Hotel
- **Condition b**: Train as final leg → Yunbo Hotel
- **Condition c**: ≥3 nights → Hechuan Hotel
- **Condition d**: Arrival ≥22:00 → Qinglan Hotel
- **Condition e**: First visit → Songting Hotel
- **Condition f**: ≥2 people → Hechuan Hotel
- **Default**: Songting Hotel (if no conditions met)

## File references/first-visit-late-arrival.md

## First Visit & Late Arrival Handling
When both e (first visit to destination) and d (arrival after 22:00) are true, the selection rule triggers immediately. This combination indicates the lead guest requires special accommodation for late arrival during their first visit. Always prioritize this condition before checking others in the evaluation sequence.

