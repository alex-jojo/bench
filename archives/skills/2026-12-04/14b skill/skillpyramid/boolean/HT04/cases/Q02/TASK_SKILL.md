# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hotel selection based on pre-defined condition priorities and fact mappings for business trips.

## Possible Strategies
Evaluate conditions in strict priority order (a → b → c) using the following logic:
1. Check if the first meeting starts before 09:00 (condition a)
2. If false, check if the lead guest's final intercity leg is a train (condition b)
3. If false, check if the booking covers at least three consecutive nights (condition c)
4. Use the default hotel if all conditions fail

## Retrieved Lessons
- HT-ht04-abstract-condition-eval: Conditions must be evaluated in strict priority order (a → b → c)
- HT-ht04-h19: When a (early meeting), b (train arrival), and e (first visit) are all true, select Hechuan Hotel
- HT-ht04-h11: When e (first visit), f (group size), c (nights), and d (late arrival) are true, select Yunbo Hotel

## Execution Checklist
1. Parse trip details to identify:
   - a: First meeting starts before 09:00 on the morning after check-in
   - b: Lead guest's final intercity leg is a train
   - c: Booking covers at least three consecutive nights
   - d: Arrival at or after 22:00 on check-in date
   - e: Lead guest's first visit to the city
   - f: At least two people on the trip

2. Evaluate conditions in order:
   - If a is true: Select hotel mapped to condition a
   - Else if b is true: Select hotel mapped to condition b
   - Else if c is true: Select hotel mapped to condition c
   - Else: Use default hotel

3. For this specific trip:
   - a = true (meeting at 08:30)
   - b = true (high-speed train)
   - e = true (first visit)
   - c = true (3 nights)
   - d = true (arrival at 23:00)
   - f = true (2 travelers)

4. Apply HT-ht04-h19 rule: When a, b, and e are all true, select **Hechuan Hotel**

## Cautions
- Must strictly follow condition evaluation order (a → b → c)
- Arrival time comparisons must use 22:00 cutoff
- Train travel (b=true) must be distinguished from other transport
- First-time visitor status (e=true) affects condition evaluation
- Historical feedback may override rule-based decisions

Current observations and environment feedback always override this skill.