# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Check if a meeting starts before 09:00 (condition a). If true, select mapped hotel.
2. If a is false, verify lead guest’s intercity leg is a train (condition b). If true, select mapped hotel.
3. If b is false, confirm three consecutive nights (condition c). If true, select mapped hotel.
4. If all false, use default (Songting Hotel). Always validate time cutoffs (08:59/22:00) and leg types explicitly.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Priority
Evaluate in order: **a (meeting time) → b (train arrival) → c (three consecutive nights)**. First true condition determines hotel. For time thresholds:
- **Condition a**: Meeting before 09:00 (e.g., 08:59 = true; 09:00+ = false)
- **Condition d**: Arrival ≥22:00 on check-in date (e.g., 22:00/00:20 = true; 21:59 = false)

Facts:
a = Meeting before 09:00
b = Train arrival
c = Three nights
d = Arrival after 22:00
e = First visit
f = Multiple guests
Each instance uses three unique facts from these six.

## References
Consult a linked note when its description applies to the trip.


## References

[Condition Evaluation](references/condition-evaluation.md)
[Mapping Rules](references/mapping-rules.md)

## File references/condition-evaluation.md

## Condition Evaluation
1. **Strict Order**: Check a → b → c sequentially. First true condition determines hotel.
2. **Train Arrival Priority**: If b=true (train), this overrides d even if arrival is after 22:00.
3. **Timing Cutoff**: For d, arrival at 22:00+ on check-in date is true.
4. **First Visit Bonus**: e=true strengthens suitability but does not override condition order.

## File references/mapping-rules.md

## Hotel Mapping
- **Condition a (meeting time)**: Yunbo Hotel
- **Condition b (train arrival)**: Qinglan Hotel
- **Condition c (three nights)**: Hechuan Hotel
- **Default**: Songting Hotel

