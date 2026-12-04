# Business Travel Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct contract hotel for a business trip based on the company's travel policy using condition evaluation logic

## Possible Strategies
Evaluate conditions in order: 
1. Check if lead guest's first visit (e) and minimum 3-night stay (c) apply
2. Check if arrival is at or after 22:00 (d)
3. Confirm if meeting starts before 09:00 (a)
Default to standard option if none apply

## Retrieved Lessons
- HT-ht09-h19: Select Yunbo Hotel if lead guest's first visit (e) is true and conditions a-d are false
- HT-ht09-h09: Select Hechuan Hotel for train arrivals after 22:00
- evaluate-conditions-select-hotel: Evaluate conditions in order and select first applicable

## Execution Checklist
1. Evaluate condition a: Meeting starts before 09:00 on morning after check-in
   - False (meeting at 09:30)
2. Evaluate condition b: Arrival via train
   - False (arrival via flight)
3. Evaluate condition c: Minimum 3-night stay
   - True (3 consecutive nights)
4. Evaluate condition d: Arrival at or after 22:00
   - False (arrival at 19:30)
5. Evaluate condition e: First visit to destination
   - True
6. Evaluate condition f: At least two people on trip
   - False (only lead guest)

Since conditions a, b, d, and f are false, and c and e are true but not part of any condition mapping, all three ordered conditions evaluate to false. According to the task structure, the default hotel selection applies.

## Cautions
- Ensure arrival time is correctly interpreted as local time
- Verify multi-night stay meets minimum 3-night requirement
- Confirm condition evaluation order follows the task structure exactly
- Default hotel selection may require additional policy knowledge

Current observations and environment feedback always override this skill.