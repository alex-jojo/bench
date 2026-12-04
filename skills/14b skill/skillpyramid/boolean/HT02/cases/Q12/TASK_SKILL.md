# Hotel Selection Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business travel policy conditions (a-f) sequentially to select the correct contract hotel from four options, prioritizing the first true condition or default if all conditions fail.

## Possible Strategies
1. Parse trip details into facts a-f (meeting time, arrival mode, nights, arrival time, first visit, group size)
2. Construct three conditions using unique facts from a-f
3. Evaluate conditions in order, selecting the first true condition's mapped hotel
4. If all conditions false, use default hotel

## Retrieved Lessons
- From HT-ht02-h05: When condition a (early meeting) is true, Qinglan Hotel is selected
- From HT-ht02-h12: When a is true, Songting Hotel is invalid
- From hotel-selection-condition-evaluation: Conditions must be evaluated in strict order (a > b > c > d > e > f)

## Execution Checklist
1. Verify condition a: Meeting starts strictly before 09:00 on day after check-in (08:20 ✅)
2. If a is true, select Qinglan Hotel (as confirmed in HT-ht02-h05)
3. If a is false, check condition b: Final intercity leg by train (23:10 arrival by train ✅ but a takes precedence)
4. If all conditions false, apply default (not needed here)

## Cautions
- Requires explicit condition-to-hotel mapping not provided in task definition
- Assumes facts are correctly parsed from narrative (e.g., "traveling alone" = f false)
- Arrival time interpretation: 23:10 on check-in date = d true (≥22:00)
- First visit = e true

Current observations and environment feedback always override this skill.