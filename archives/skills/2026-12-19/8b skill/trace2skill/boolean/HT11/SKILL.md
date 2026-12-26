# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Extract all six facts (a-f) from the trip itinerary.
2. Evaluate conditions in strict order: a → b → c. Use the first true condition to select the hotel.
3. For condition b, verify the lead guest's intercity leg: train = true; coach/flight/car = false.
4. Confirm meeting times for condition a (strictly before 09:00) and arrival times for condition d (≥22:00).
5. Ensure the booking spans three consecutive nights for condition c.
6. If all conditions fail, use the default hotel (Songting Hotel).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Evaluation & Hotel Mapping
1. **Priority Order**: Evaluate in strict sequence: a (meeting before 09:00) → b (train arrival) → c (3+ nights). First true condition determines the hotel. Default applies if all are false.
2. **Condition-to-Hotel Mapping**: 
   - a = Qinglan Hotel
   - b = Hechuan Hotel
   - c = Yunbo Hotel
   - Default = Songting Hotel
3. **Key Rules**: 
   - Condition b: True only for train arrivals (high-speed or conventional). False for coach, flight, or car.
   - Condition a: Meeting strictly before 09:00 (e.g., 08:59 = true, 09:00 = false).
   - Condition d: Arrival ≥22:00 on check-in date (e.g., 22:00 or 00:20 next day = true).
4. **Fact Verification**: Cross-check all timings and transport types directly from the itinerary. Use exact comparisons for accuracy.

## References
Consult a linked note when its description applies to the trip.


## References

[references/transport-classification.md](references/transport-classification.md) | Intercity transport type classification (train vs flight/car/coach).
[references/condition-order.md](references/condition-order.md) | Detailed explanation of condition prioritization and evaluation logic.

## File references/condition-order.md

## Condition Evaluation Priority
Always check conditions in this order: a (meeting before 09:00) → b (train arrival) → c (three consecutive nights) → default. The first true condition determines the hotel selection. This sequence ensures alignment with the policy's rule prioritization.

## File references/transport-classification.md

## Intercity Transport Classification
- **Train**: High-speed or conventional passenger train = b = true
- **Flight/Car/Coach**: Any air, road, or intercity coach transport = b = false
- Always use the lead guest's final intercity leg (ignore local transfers)

