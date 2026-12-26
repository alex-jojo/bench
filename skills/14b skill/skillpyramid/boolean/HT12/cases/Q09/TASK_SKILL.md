# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel selection by evaluating trip conditions (a-f) in strict order using shared evaluation logic, with Qinglan Hotel as the default fallback.

## Possible Strategies
Evaluate conditions a→b→c→d→e→f in sequence. The first true condition determines the hotel. If all conditions are false, use Qinglan Hotel as the default.

## Retrieved Lessons
- HT-ht12-h14: Uses conditions c, d, e for hotel selection
- HT-ht12-h10: Maps condition a to Songting Hotel
- ht-evaluate-conditions-in-order: Evaluates conditions sequentially

## Execution Checklist
1. Parse trip details to extract:
   - Meeting time after check-in (a)
   - Final intercity leg type (b)
   - Booking duration (c)
   - Hotel arrival time (d)
   - First visit status (e)
   - Number of travelers (f)

2. Evaluate conditions in strict order:
   - a: Is the first meeting strictly before 09:00 on the morning after check-in?
     - False (meeting at 14:00)
   - b: Is the final intercity leg a train?
     - False (flight used)
   - c: Does the booking cover at least three consecutive nights?
     - False (one night)
   - d: Is arrival at or after 22:00 on check-in date?
     - False (arrival at 20:40)
   - e: Is this the lead guest's first visit?
     - False (visited before)
   - f: Are at least two people on the trip?
     - True (3 travelers)

3. Select the first true condition:
   - Condition f is true, but no explicit hotel mapping exists for f in retrieved skills
   - Default to Qinglan Hotel as per shared evaluation rules

## Cautions
- Condition mappings to hotels are not explicitly defined in task context
- Default Qinglan Hotel is used when no condition is explicitly mapped
- Ensure time comparisons use strict thresholds (22:00 for d, 09:00 for a)

Current observations and environment feedback always override this skill.