# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Evaluate conditions in order**: Check condition a (meeting time) first, then condition b (train arrival), followed by condition c (consecutive nights).
2. **Strict time parsing**: Use 24-hour format. For condition a, 08:59 is true; 09:00 is false. For condition d, 22:00+ is true; 21:59 is false.
3. **Verify stay duration**: Explicitly count consecutive booked nights for condition c.
4. **Default fallback**: If all conditions fail, select Songting Hotel.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition-to-Hotel Mapping
- **Condition a (meeting before 09:00)** → Qinglan Hotel
- **Condition b (train arrival)** → Yunbo Hotel
- **Condition c (3+ nights)** → Hechuan Hotel
- **Default (all false)** → Songting Hotel

### Evaluation Order
Always check **a → b → c** sequentially. Select the hotel for the first true condition. If all false, use the default (Songting Hotel).

### Time Thresholds
- **Condition a**: 08:59 is true; 09:00+ is false.
- **Condition d**: Arrival at/after 22:00 is true; before 22:00 is false.

### Verification Steps
- Confirm stay duration matches 'three consecutive nights' for condition c.
- Cross-check arrival time against 22:00 cutoff for condition d.
- Verify lead guest's first visit (e) and group size (f) as required.

## References
Consult a linked note when its description applies to the trip.

[Condition Details](references/condition-evaluation.md) - Deep dive into condition logic and mapping
[Transport Classification](references/transport-classification.md) - Exact rules for intercity leg verification
[Arrival Time Checks](references/arrival-time-checks.md) - Time cutoff validation procedures


## File references/arrival-time-checks.md

## Arrival Time Evaluation
- Convert arrival time to 24-hour format
- Compare to 22:00 cutoff on check-in date
- 00:20 next day = same booked night (d=true)

### Intercity Leg Verification
- Flight/coach/car = condition b false
- Train (high-speed or conventional) = condition b true
- Confirm this is the lead guest's final intercity leg

## File references/condition-evaluation.md

## Condition Evaluation Guide
1. **Condition a**: Check if a meeting starts strictly before 09:00 on the day after check-in.
2. **Condition b**: Confirm the lead guest's final intercity leg is a train (high-speed or conventional). Flight, bus, or car = false.
3. **Condition c**: Verify the booking covers at least three consecutive nights.
4. **Default**: Select Songting Hotel if all conditions are false.

Always select the hotel corresponding to the first true condition in this order.

## File references/transport-classification.md

### Intercity Transport Classification
- **Train**: High-speed or conventional passenger train → condition b = true
- **Coach/Bus/Flight/Car**: condition b = false
- Always use the lead guest's final leg to destination for condition b evaluation

