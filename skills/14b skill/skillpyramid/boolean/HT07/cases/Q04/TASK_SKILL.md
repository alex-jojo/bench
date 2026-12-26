# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct contract hotel for a business trip based on the company's travel policy, evaluating conditions related to arrival time, travel method, meeting schedules, and trip duration.

## Possible Strategies
Evaluate conditions a-f against trip details, apply ordered condition checks from retrieved skills, and select hotel based on first-matching rule or default Qinglan Hotel.

## Retrieved Lessons
- HT-ht07-h19: Train arrival (b=true) + late arrival (d=true) + early meeting (a=true) → Hechuan Hotel
- HT-ht07-h14: Train arrival (b=true) + group travel (f=true) → Hechuan Hotel
- HT-ht07-h11: Late arrival (d=true) + 3-night stay (c=true) + solo travel (f=false) → Qinglan Hotel
- HT-ht07-h07: First visit (e=true) + 3-night stay (c=true) → Yunbo Hotel
- HT-ht07-h17: First visit (e=true) + train arrival (b=true) → Hechuan Hotel
- HT-ht07-h04: Late arrival (d=true) + short stay (c=false) → Qinglan Hotel

## Execution Checklist
1. Parse trip details into conditions a-f:
   - a: Meeting starts before 09:00 next morning (false: 09:30)
   - b: Final intercity leg is train (true: high-speed train)
   - c: Booking covers ≥3 consecutive nights (false: 1 night)
   - d: Arrival ≥22:00 on check-in date (false: 19:30)
   - e: First visit to destination (false: has visited before)
   - f: ≥2 people on trip (false: only lead guest)

2. Evaluate conditions in order:
   - Check if any of the retrieved skill conditions apply (none do)
   - If no conditions match, use default Qinglan Hotel

3. Select hotel based on first-matching condition or default

## Cautions
- Default Qinglan Hotel is selected when all conditions fail
- Must strictly follow condition evaluation order
- Arrival time comparisons require precise local time parsing
- Condition f (group travel) is false when only lead guest is traveling

Current observations and environment feedback always override this skill.