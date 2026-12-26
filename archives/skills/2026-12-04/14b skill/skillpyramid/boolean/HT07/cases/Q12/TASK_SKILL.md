# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on company travel policy conditions involving check-in timing, travel mode, and trip duration.

## Possible Strategies
Evaluate three ordered conditions using facts about meeting times, arrival times, travel mode, trip duration, first-time visits, and group size. Select the first matching condition's associated hotel or use a default.

## Retrieved Lessons
- HT-ht07-h10: Late arrival and three-night stays influence hotel selection
- HT-ht07-h13: Intercity transport and meeting timing affect condition evaluation
- HT-ht07-h06: First-time visitors with multiple travelers get priority mapping

## Execution Checklist
1. Parse trip facts into boolean values for conditions a-f:
   - a: Meeting starts before 09:00 on the morning after check-in (true)
   - b: Lead guest arrives by train (false - intercity coach)
   - c: Booking covers 3+ consecutive nights (true)
   - d: Arrival at or after 22:00 on check-in date (false - 21:59)
   - e: First visit to destination (true)
   - f: At least 2 travelers (true)

2. Evaluate conditions in strict order:
   - Condition 1: a (true) → Select Songting Hotel
   - If Condition 1 is false, evaluate Condition 2: (c AND e) (true)
   - If Condition 2 is false, evaluate Condition 3: (f AND d) (false)

3. Map the first true condition to hotel:
   - Condition 1 (a) → Songting Hotel
   - Condition 2 (c AND e) → Yunbo Hotel
   - Condition 3 (f AND d) → Hechuan Hotel
   - Default → Qinglan Hotel

## Cautions
- Conditions must be evaluated in strict order
- Default hotel selection is only used when all conditions fail
- Intercity coach arrival (b=false) affects condition evaluation differently than train arrivals

Current observations and environment feedback always override this skill.