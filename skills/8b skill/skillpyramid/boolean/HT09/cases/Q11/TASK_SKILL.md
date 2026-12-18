# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on the first true condition among a, b, c or the default logic, following company travel policies.

## Possible Strategies
1. Evaluate conditions in strict order: a → b → c
2. Map first true condition to corresponding hotel:
   - a = Yunbo Hotel (meeting before 09:00)
   - b = Qinglan Hotel (train arrival)
   - c = Hechuan Hotel (3+ consecutive nights)
3. Use default (Songting Hotel) if all conditions are false

## Retrieved Lessons
- When b = true (train arrival) and is first true condition → Qinglan Hotel (ht-ht09-h01)
- When a = true (meeting before 09:00) → Yunbo Hotel (ht-ht09-h07)
- When c = true (3+ consecutive nights) → Hechuan Hotel (HT-ht09-h05)
- Default selection (Songting Hotel) requires all a/b/c to be false

## Execution Checklist
1. Check if condition a is true: 
   - Is the first meeting strictly before 09:00 on check-in day? 
   - (Current observation: meeting starts at 09:10 → a = false)
2. If a is false, check condition b: 
   - Was the lead guest's final intercity leg a train? 
   - (Current observation: arrived by intercity train → b = true)
3. If b is true, select Qinglan Hotel
4. If b is false, check condition c: 
   - Does the booking cover at least three consecutive nights? 
   - (Current observation: 5-night stay → c = true)
5. If c is true, select Hechuan Hotel
6. If all conditions are false, use default (Songting Hotel)

## Cautions
- Conditions must be evaluated in strict order: a → b → c
- Arrival time after 22:00 (d) and group size (f) are not part of primary conditions
- Default selection only applies when all primary conditions are false
- The lead guest's first visit (e) affects other policies but not this selection logic

Current observations and environment feedback always override this skill.