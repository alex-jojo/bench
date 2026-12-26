# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip itinerary by evaluating conditions a-f in sequence and selecting the first true condition's mapped hotel.

## Possible Strategies
Evaluate conditions in the order a → b → c → d → e → f. Use the first true condition to select the corresponding hotel from the mapping:
- a (early meeting): Qinglan Hotel (HT-ht02-h01)
- d (late arrival): Yunbo Hotel (HT-ht02-h17)
- e (first visit): Songting Hotel (HT-ht02-h18)

## Retrieved Lessons
- **HT-ht02-h17**: Selects Yunbo Hotel when condition d (arrival ≥22:00) is the first true condition.
- **HT-ht02-h01**: Maps Qinglan Hotel to condition a (early meeting) when a is true.
- **HT-ht02-h04**: Excludes Qinglan Hotel when a is true and e is false.

## Execution Checklist
1. Parse trip details:
   - Arrival time: 00:20 on day after check-in → d = true
   - Meeting time: 08:45 → a = true
   - First visit: false (lead guest has visited before) → e = false
   - Group size: 1 person → f = false
   - Transport: flight → b = false
   - Nights: 1 → c = false

2. Evaluate conditions in sequence:
   - a is true (meeting before 09:00) → select Qinglan Hotel
   - However, HT-ht02-h04 states Qinglan Hotel is excluded when a is true and e is false
   - Apply HT-ht02-h04: Exclude Qinglan Hotel, then use core evaluation logic

3. Core evaluation logic returns a as first true condition
4. Apply HT-ht02-h04 exclusion: Qinglan Hotel is excluded
5. Default to next true condition in sequence (d = true)
6. Select Yunbo Hotel (HT-ht02-h17) as d is the next true condition

## Cautions
- Ensure condition ordering aligns with a → b → c → d → e → f
- Verify condition a and e status before applying HT-ht02-h04 exclusion
- Default to d-mapped hotel (Yunbo Hotel) if a is excluded

Current observations and environment feedback always override this skill.