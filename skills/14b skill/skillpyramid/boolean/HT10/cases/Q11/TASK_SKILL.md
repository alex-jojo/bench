# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on the company's travel policy conditions for business trips.

## Possible Strategies
Evaluate conditions in the order of d (arrival time), a (meeting time), and e (first visit), prioritizing d over a as per task rules. Use the single-condition-hotel-selector to map true conditions to specific hotels.

## Retrieved Lessons
- **condition-d-yunbo-hotel-selector**: Maps condition d (arrival ≥22:00) to Yunbo Hotel
- **HT-HT10-H01 - Condition-A-Hechuan-Hotel-Selector**: Maps condition a (early meeting) to Hechuan Hotel
- **HT-ht10-h05**: Rules out Hechuan Hotel when condition a is true and e is also true

## Execution Checklist
1. **Check condition d**: Compare arrival time (23:10) with 22:00 on check-in date
   - True: Select Yunbo Hotel via single-condition-hotel-selector
2. **If d is false**, check condition a: Meeting starts before 09:00 (08:20 is true)
   - True: Would select Hechuan Hotel, but HT-ht10-h05 rules this out for this scenario
3. **If a is false**, check condition e: First visit to the city (true)
   - No direct hotel mapping for e in retrieved skills

## Cautions
- Feedback H05 indicates Hechuan Hotel is not valid for this case even if condition a is true
- Must prioritize condition d over a when both are true
- Arrival by train (b=true) and first visit (e=true) may influence condition ordering

Current observations and environment feedback always override this skill.