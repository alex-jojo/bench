# Hotel Selection Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business trip itineraries against company policy conditions to select the appropriate contract hotel from four options.

## Possible Strategies
Evaluate conditions in strict order (a → b → c → d → e → f) using the condition evaluation logic. When condition d (arrival after 22:00) is true, select Yunbo Hotel. If all conditions are false, use the default hotel.

## Retrieved Lessons
- **condition-d-to-yunbo-hotel-mapping**: When the lead guest arrives at or after 22:00 on the check-in date (d = true), select Yunbo Hotel.
- **HT-ht10-h07**: Combines consecutive nights (c) and first visit (e) for Qinglan Hotel, but these conditions are not met in this case.
- **HT-ht10-h02**: Handles early meeting time (a) condition, but a is false here.

## Execution Checklist
1. Parse trip details to determine condition status (a-f):
   - a: Meeting starts before 09:00 on the morning after check-in (false here)
   - b: Final intercity leg is a train (false, arrival by car)
   - c: At least three consecutive nights (false, only two nights)
   - d: Arrival at or after 22:00 on check-in date (true, 23:10)
   - e: First visit to the city (false)
   - f: At least two people on trip (false, traveling alone)
2. Evaluate conditions in order until the first true condition is found (d is true)
3. Map true condition to hotel selection:
   - d = true → **Yunbo Hotel**

## Cautions
- Must strictly follow the evaluation order (a → b → c → d → e → f)
- Default hotel selection is not explicitly defined in retrieved skills but should be used if all conditions are false
- Verify arrival time is correctly parsed as local time to the destination

Current observations and environment feedback always override this skill.