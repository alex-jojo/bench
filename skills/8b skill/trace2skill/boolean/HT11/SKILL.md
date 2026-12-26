# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in this exact order: a → b → c. 2. For condition b, prioritize train arrivals (high-speed or conventional) over flights, buses, or cars. 3. Select the first true condition's mapped hotel; use the default (Songting Hotel) if all are false. 4. Verify time thresholds: 08:59 meets condition a, 21:59 fails condition d. 5. Confirm all trip facts (arrival time, group size, prior visits) against conditions before final selection.

## Company Evidence
Use the observations recorded for this company to guide the choice.

1. **Condition Order**: Evaluate conditions in strict sequence: a (meeting before 09:00) → b (train arrival) → c (three+ nights). First true condition dictates hotel selection. Default (Songting Hotel) applies if all false.
2. **Time Thresholds**: 09:00/22:00 are strict cutoffs (e.g., 08:59 = a=true, 21:59 = d=false). Always compare times literally.
3. **Travel Method**: Verify lead guest's intercity leg (train = b=true; flight/bus/car = b=false). Confirm arrival time against 22:00 for condition d.
4. **Stay Duration**: Count consecutive booked nights for condition c. Cross-check group size (f) and prior visits (e) against trip facts.
5. **Condition Mapping**: a → Qinglan Hotel, b → Yunbo Hotel, c → Hechuan Hotel, default → Songting Hotel.
6. **Examples**: H04 used condition a (meeting at 08:30) to select Hechuan Hotel. H06 used condition c (three-night stay) to select Hechuan Hotel. H07 used the default (all conditions false) to select Songting Hotel.

## References
Consult a linked note when its description applies to the trip.


## References

[condition-evaluation.md](references/condition-evaluation.md) - Detailed condition priority, time validation, and fact mapping workflow
[train-arrival.md](references/train-arrival.md) - Steps for evaluating condition b, including intercity leg verification

## File references/condition-evaluation.md

## Condition Evaluation Protocol
1. **Strict Order**: Always check conditions a → b → c sequentially.
2. **Time Checks**: 
   - Condition a: Meeting strictly before 09:00 on day after check-in (e.g., 08:59 is true).
   - Condition d: Arrival ≥22:00 on check-in date (e.g., 22:00 or 00:20 next day).
3. **Fact Mapping**: Each of the six facts (a-f) appears exactly once across conditions.

## File references/train-arrival.md

## Train Arrival Condition
Condition b is true if the lead guest's final intercity leg is a train (high-speed or conventional). Ignore local transfers. False for coach, flight, or car. Verify the trip's final leg details before applying this condition.

