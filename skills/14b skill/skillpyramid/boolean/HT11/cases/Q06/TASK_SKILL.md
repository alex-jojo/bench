# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate hotel booking conditions based on trip duration, arrival time, guest history, and transport type to select the appropriate contract hotel.

## Possible Strategies
1. Parse trip details to extract facts (a-f)
2. Evaluate conditions in order: a → d → e → b → c → f
3. Select hotel based on first true condition:
   - a (early meeting) → Yunbo Hotel
   - d (late arrival) → Hechuan Hotel
   - e (first visit) → Hechuan Hotel
   - b (train arrival) → Qinglan Hotel
   - c (3+ nights) → Songting Hotel
   - f (group travel) → Songting Hotel
4. Default to Songting Hotel if no conditions match

## Retrieved Lessons
- From HT-ht11-h09: Condition a (early meeting) maps to Yunbo Hotel when true
- From HT-ht11-h05: When a is true and e is false, Hechuan Hotel is not the correct choice
- From HT-ht11-h17: Condition a takes precedence over other conditions in evaluation order

## Execution Checklist
1. Check if meeting starts before 09:00 on the day after check-in (a)
   - True: Select Yunbo Hotel
2. If a is false, check if arrival is after 22:00 on check-in date (d)
   - True: Select Hechuan Hotel
3. If d is false, check if this is the guest's first visit (e)
   - True: Select Hechuan Hotel
4. If e is false, check if final transport was a train (b)
   - True: Select Qinglan Hotel
5. If b is false, check if booking covers ≥3 nights (c)
   - True: Select Songting Hotel
6. If all conditions false, default to Songting Hotel

## Cautions
- Arrival time comparisons must account for date boundaries (e.g., 00:20 is after 22:00 on check-in date)
- Inter-city transport type must be explicitly identified (flight ≠ train)
- Group size (f) is only relevant when ≥2 people are traveling
- Condition order is critical - earlier conditions override later ones

Current observations and environment feedback always override this skill.