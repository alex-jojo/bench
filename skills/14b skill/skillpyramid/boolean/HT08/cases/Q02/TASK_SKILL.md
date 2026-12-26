# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the appropriate contract hotel for a business trip based on six specific conditions (a-f) and their logical combinations, following a strict evaluation order.

## Possible Strategies
Evaluate conditions in order of priority:
1. Check if condition a (meeting before 09:00 and arrival after 22:00) is true
2. Check if condition b (train arrival and first visit) is true
3. Check if condition c (three+ nights and at least two travelers) is true
4. Default to remaining hotel option

## Retrieved Lessons
- HT-ht08-h10: Hotel selection based on consecutive nights (c) and late-night arrival (d)
- HT-ht08-h16: Hotel selection based on train arrival (b) and morning meeting (a)
- HT-ht08-h18: Avoid Qinglan Hotel when arrival is after 22:00 (d = true)
- evaluate-condition-a-check: Meeting time evaluation logic

## Execution Checklist
1. Parse trip details:
   - Check-in date
   - Meeting time (local to destination)
   - Arrival time (local to destination)
   - Number of consecutive nights
   - Traveler count
   - Arrival mode (train, flight, etc.)

2. Evaluate conditions in order:
   - [reuse skill: evaluate-condition-a-check] to determine if meeting starts before 09:00
   - If condition a is true (meeting before 09:00) and arrival is after 22:00 (d = true), select corresponding hotel
   - If condition b is true (arrival by train) and first-time visitor (e = true), select corresponding hotel
   - If condition c is true (three+ nights) and at least two travelers (f = true), select Hechuan Hotel
   - If all conditions false, use default hotel

3. Apply constraints:
   - Only trains (not flights/coaches) trigger condition b
   - Qinglan Hotel is excluded when arrival is after 22:00 (d = true)
   - Condition a must be evaluated first

## Cautions
- Ensure arrival time is interpreted correctly relative to check-in date
- Verify transport mode classification (flight vs train)
- Confirm "first visit" and "single traveler" facts are properly applied
- Default hotel selection should only occur when all conditions are false

Current observations and environment feedback always override this skill.