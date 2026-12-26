# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Evaluate three ordered conditions in sequence: a → b → c. If all are false, use the default Qinglan Hotel.
2. For condition a: Verify meeting time is strictly before 09:00 on the morning after check-in (e.g., 08:59 valid, 09:00 invalid).
3. For condition b: Use lead guest's final intercity train arrival (not bus, flight, or car).
4. For condition c: Confirm booking covers ≥3 consecutive nights.
5. Cross-reference trip facts with the condition mapping guide in References.

## Company Evidence
Use the observations recorded for this company to guide the choice.

Evaluation Order Priority:
1. Condition a (meeting before 09:00) > 2. Condition b (train arrival) > 3. Condition c (3+ nights) > 4. Default (Qinglan Hotel)

Condition-Hotel Mapping:
- a (meeting before 09:00) → Qinglan Hotel (H08 example)
- e + a (first visit + meeting before 09:00) → Songting Hotel (H02 example)
- b + d (train arrival after 22:00) → Yunbo Hotel
- c + f (3+ nights + ≥2 travelers) → Hechuan Hotel
- Default → Qinglan Hotel

Transport Type Check:
Only trains (high-speed or conventional) satisfy condition b. Buses, flights, and cars do not.

Example H06: Meeting at 08:30 triggers condition a. Lead guest's high-speed train (intercity) triggers condition b. Agents must prioritize these explicit thresholds and validate travel modes strictly to avoid misselection.

## References
Consult a linked note when its description applies to the trip.

See [Condition Mapping Table](references/condition-mapping.md) for structured correlation between trip facts and condition requirements.


## File references/condition-mapping.md

# Condition Fact Mapping

## Trip Fact to Condition Logic
| Trip Fact | Applies To | Condition Logic |
|---|---|---|
| Arrival after 22:00 | Condition d | True if ≥22:00 on check-in date |
| Meeting before 09:00 next day | Condition a | True if <09:00 after check-in |
| 3+ consecutive nights | Condition c | Must be ≥3 nights |
| First-time visitor | Condition e | True if explicitly stated |
| Intercity train arrival | Condition b | True for trains, false for buses/flights |
| Group size ≥2 | Condition f | Must have ≥2 people |

## Condition-to-Hotel Mapping
| Condition | Hotel |
|---|---|
| a | Qinglan Hotel |
| b + d | Yunbo Hotel |
| c + f | Hechuan Hotel |
| Default | Qinglan Hotel |

