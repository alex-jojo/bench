---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Extract all six facts (a-f) from the trip itinerary.
2. Evaluate conditions in strict order: a → b → c. For d, compare arrival time to 22:00 exactly. For e, note lead guest's visit status. For f, confirm ≥2 people.
3. Select the hotel corresponding to the first true condition. If all false, use the default hotel (Songting Hotel).
4. Always verify lead guest's intercity leg type for condition b.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Key Validation Rules
1. **Time Conditions**: Verify arrival time ≥22:00 (e.g., 22:00 or 00:20 next day) for condition d; confirm meeting time <09:00 (e.g., 08:59 is true, 09:00 is false) for condition a.
2. **Transport Type**: Check lead guest's final intercity leg: train = condition b true; coach/bus/car = condition b false.
3. **Evaluation Order**: Always check conditions in sequence: a → b → c. First true condition determines selection; use default if all false.

### Condition-to-Hotel Mapping
- If condition b is true (train arrival): Select Qinglan Hotel
- If condition c is true (3+ nights): Select Yunbo Hotel
- If condition d is true (arrival ≥22:00): Select Hechuan Hotel
- Default (none of above): Select Songting Hotel

### Success/Failure Examples
- H01: b=true (high-speed train) + d=true (22:30 arrival) → Songting Hotel
- H09: a=true (08:30 meeting) → Qinglan Hotel
- H11: d=true (22:30 arrival) + f=true (≥2 people) → Yunbo Hotel
- H12: f=true (2 people) but c=false (only 2 nights) → default (Songting Hotel)

## References
Consult a linked note when its description applies to the trip.

Consult a linked note when its description applies to the trip.
Time Cutoff Guide explains precise handling of arrival times and meeting start times.
Condition Details - Learn how to assess each condition's criteria, including train vs flight arrivals and arrival time cutoffs.
