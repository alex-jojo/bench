# Hotel Policy Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate business travel booking conditions to select the correct contract hotel from four options.

## Possible Strategies
Evaluate conditions in order of priority: 
1. Check if the meeting starts before 09:00 (a) and the lead guest arrives by train (b) and is visiting for the first time (e)
2. Check if arrival is after 22:00 (d) and the stay is three+ nights (c)
3. Default to other conditions if none above apply

## Retrieved Lessons
- When a (early meeting), b (train arrival), and e (first visit) are all true, select Hechuan Hotel (HT-ht04-h19)
- When a is true but e is false (prior visit), Yunbo Hotel may apply (HT-ht04-h15)
- When e (first visit), f (group size), c (3+ nights), and d (late arrival) are true, Yunbo Hotel applies (HT-ht04-h11)

## Execution Checklist
1. Confirm a = true: Meeting starts before 09:00 next morning (08:30 in this case)
2. Confirm b = true: Lead guest's final intercity leg is a train (high-speed train used)
3. Confirm e = true: First visit to destination city
4. If all three (a, b, e) are true, select Hechuan Hotel
5. If not, check if d (arrival ≥22:00) and c (3+ nights) are true
6. If not, use default mapping based on remaining conditions

## Cautions
- Always evaluate conditions in the specified order
- Arrival time (d) and stay duration (c) only matter if earlier conditions are false
- First-time visits (e) and group size (f) may influence lower-priority conditions
- Confirm hotel mappings match current policy rules

Current observations and environment feedback always override this skill.