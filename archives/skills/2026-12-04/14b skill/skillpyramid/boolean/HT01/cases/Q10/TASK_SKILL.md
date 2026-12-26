# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel from four options based on a business trip itinerary and predefined condition priority order (a > d > e > c > b > f).

## Possible Strategies
1. Parse the trip details into the six facts (a-f)
2. Evaluate conditions in strict priority order (a > d > e > c > b > f)
3. Apply hotel selection rules from retrieved skills based on the first true condition
4. Use default if no conditions are met

## Retrieved Lessons
- "evaluate-conditions-for-hotel-selection" defines the condition evaluation priority order (a > d > e > c > b > f)
- "HT-ht01-h18" selects Qinglan Hotel when e (first visit) is the first true condition and b (train arrival) is also true
- "HT-ht01-h09" selects Qinglan Hotel when c (3+ nights) is the first true condition and b (train arrival) is also true

## Execution Checklist
1. Parse trip details into facts:
   - a: Meeting starts before 09:00 on morning after check-in
   - d: Arrival at or after 22:00 on check-in date
   - e: First visit to destination city
   - c: At least three consecutive nights
   - b: Lead guest's final intercity leg is a train
   - f: At least two people on trip

2. Evaluate conditions in priority order (a > d > e > c > b > f):
   - Check if a is true (meeting before 09:00)
   - If false, check if d is true (arrival ≥22:00)
   - If false, check if e is true (first visit)
   - If false, check if c is true (3+ nights)
   - If false, check if b is true (train arrival)
   - If false, check if f is true (≥2 travelers)

3. Apply hotel selection rules:
   - If e is the first true condition and b is true → Qinglan Hotel (from HT-ht01-h18)
   - If c is the first true condition and b is true → Qinglan Hotel (from HT-ht01-h09)
   - If b is the first true condition and f is true → Yunbo Hotel (from ht-ht01-h16)
   - If a is the first true condition → Exclude Hechuan Hotel (from ht-ht01-h06)

4. If no conditions are met, use default hotel selection (not specified in this task)

## Cautions
- Requires precise mapping of conditions to hotels not explicitly defined in retrieved skills
- Must handle condition combinations as per task structure
- The lead guest's travel status (alone vs. group) affects condition f evaluation
- Arrival time must be compared to 22:00 on check-in date for condition d
- Train travel (b) is only true for trains, not buses, flights, or cars

Current observations and environment feedback always override this skill.