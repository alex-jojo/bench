# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel from four options based on company travel policy conditions involving arrival time, transportation mode, and trip duration.

## Possible Strategies
Evaluate three ordered conditions derived from trip details (arrival time, transportation mode, and trip duration) against predefined hotel selection rules, prioritizing conditions that match the lead guest's travel parameters.

## Retrieved Lessons
- HT-ht08-h16: Qinglan Hotel selection based on train arrival after 22:00 and early morning meeting
- HT-ht08-h10: Hechuan Hotel for three-night stays with late check-in
- HT-ht08-h13: Hechuan Hotel selection when final leg is by train and condition a is false

## Execution Checklist
1. Evaluate condition a: Check if meeting starts strictly before 09:00 on morning after check-in date
   - Meeting is at 14:00 → condition a is false
2. Evaluate condition b: Check if lead guest's final intercity leg is a train
   - High-speed train → condition b is true
3. Evaluate condition c: Check if booking covers at least three consecutive nights
   - One night → condition c is false
4. Evaluate condition d: Check if arrival is at or after 22:00 on check-in date
   - Arrival at 20:40 → condition d is false
5. Apply HT-ht08-h13 rule: If condition b is true and condition a is false → select Hechuan Hotel

## Cautions
- Must strictly follow the ordered condition evaluation sequence
- Arrival time comparisons require local time zone awareness
- Train travel status (b) excludes local transfers after arrival

Current observations and environment feedback always override this skill.