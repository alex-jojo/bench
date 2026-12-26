# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel selection for a business trip based on arrival time (d), travel method (b), meeting timing (a), and trip duration (c), with fallback to Qinglan Hotel when no conditions apply.

## Possible Strategies
Evaluate conditions in order: 
1. Check if the lead guest arrives after 22:00 on check-in date (d = true)
2. Check if the final intercity leg is a train (b = true)
3. Check if the meeting starts before 09:00 (a = true)
If none apply, default to Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h19: Hechuan Hotel is selected when a (meeting before 09:00), b (train arrival), and d (arrival after 22:00) are all true.
- HT-ht07-h11: Qinglan Hotel is selected when d (arrival after 22:00), c (three consecutive nights), and f (solo travel) are true.
- HT-ht07-h10: Hechuan Hotel is selected when c (three consecutive nights) and d (arrival after 22:00) are true.

## Execution Checklist
1. **Verify arrival time (d):** 
   - Arrival is at 00:20 on the day after check-in → d = true
2. **Check travel method (b):** 
   - High-speed train → b = true
3. **Validate meeting time (a):** 
   - Meeting at 14:00 → a = false
4. **Determine trip duration (c):** 
   - One night → c = false
5. **Evaluate conditions in order:**
   - a = false → proceed
   - b = true → select hotel associated with b
   - However, b alone does not trigger any specific hotel in the retrieved skills
6. **Apply fallback logic:**
   - Since c = false and a = false, and no higher-priority conditions apply, default to Qinglan Hotel

## Cautions
- Must strictly follow condition evaluation order (a → b → c)
- Default to Qinglan Hotel when all conditions fail
- Ensure arrival time is interpreted correctly across day boundaries
- Verify group travel (f) status is accurately determined

Current observations and environment feedback always override this skill.