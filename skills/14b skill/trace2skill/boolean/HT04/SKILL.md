# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Evaluate conditions in strict order: a (meeting time) → b (travel mode) → c (three nights). Use the first true condition's mapped hotel. If all are false, select the default hotel (Songting Hotel).
2. For condition a: Check if the first meeting starts strictly before 09:00 the morning after check-in (e.g., 08:59 is true, 09:00 is false).
3. For condition b: Confirm the lead guest's final intercity leg is a train (high-speed or conventional passenger train) - buses, flights, and cars do not qualify.
4. For condition c: Ensure the booking includes at least three consecutive nights (two nights is false).
5. Cross-reference all itinerary facts (transport, duration, prior visits) against conditions before selecting a hotel.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- ✅ Check arrival time against 22:00 cutoff for condition d (arrivals before 22:00 on check-in date explicitly fail).
- ✅ Confirm intercity transport type for condition b (only trains qualify).
- ✅ Validate minimum nights (≥3) for condition c.
- ✅ Verify meeting time <09:00 for condition a.
- ✅ Check if this is the lead guest's first visit (e = false if not first visit).
- ✅ Confirm ≥2 people on the trip (f).
- 📌 Evaluate these six facts about the trip:
  a = Meeting starts before 09:00 the morning after check-in (e.g., 08:59 is true)
  b = Lead guest's final intercity leg is by train (not bus/car/flight)
  c = Booking covers ≥3 consecutive nights
  d = Hotel arrival is at/after 22:00 on check-in date (e.g., 22:00 or 00:20 next day)
  e = Lead guest's first visit to destination
  f = At least two people on trip (including lead guest)
- 📌 **Examples from successful cases**:
  - H02: Train arrival (b=true) + arrival after 22:00 (d=true) → Qinglan Hotel.
  - H03: Train arrival (b=true) + three-night stay (c=true) + late check-in (d=true) → Songting Hotel (condition b takes priority).
  - H06: Late check-in (d=true) + prior visit (e=false) → Hechuan Hotel.
  - H07: Prior visit (e=false) + train arrival (b=true) + pre-22:00 arrival (d=false) + early meeting (a=true) → Songting Hotel (condition a takes priority).
  - H08: Early meeting (a=true) overrides other conditions (e=true, c=true) → Songting Hotel.

## References
Consult a linked note when its description applies to the trip.

[Condition Evaluation Examples](references/condition-examples.md) | [Condition-Hotel Mapping](references/condition-mapping.md)


## File references/condition-examples.md

---
name: condition-examples
description: Detailed examples of condition evaluation
---

## Example 1: Condition a
**Trip Fact**: Meeting at 08:20
**Evaluation**: True (strictly before 09:00)

## Example 2: Condition d
**Trip Fact**: Arrival at 23:10 on check-in date
**Evaluation**: True (≥22:00)

## Example 3: Condition f
**Trip Fact**: Lead guest traveling alone
**Evaluation**: False (requires ≥2 people)

## Example 4: Condition b
**Trip Fact**: Final leg is a high-speed train
**Evaluation**: True (train = b = true)

## Example 5: Condition b (false)
**Trip Fact**: Final leg is a flight
**Evaluation**: False (flight = b = false)

## File references/condition-mapping.md

```markdown
# Condition-Hotel Mapping

## Default Hotel
Songting Hotel

## Condition a (meeting <09:00)
Songting Hotel

## Condition b (train arrival)
Yunbo Hotel

## Condition c (≥3 nights)
Hechuan Hotel

## Condition d (arrival ≥22:00)
Qinglan Hotel

## Condition e (first visit)
Songting Hotel

## Condition f (≥2 people)
Yunbo Hotel
```

