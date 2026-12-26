# Business Trip Hotel Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel selection for a business trip based on company policy conditions, prioritizing evaluation of condition a (meeting time), then condition b (train arrival), then condition c (consecutive nights).

## Possible Strategies
Evaluate conditions in order: 
1. Check if meeting starts before 09:00 (condition a) using shared logic
2. If false, check if train arrival (condition b) and late-night arrival (condition d)
3. If false, check if three consecutive nights (condition c) and late-night arrival (condition d)
4. If all false, use default hotel

## Retrieved Lessons
- HT-ht08-h16: Qinglan Hotel is selected when lead guest arrives by train after 22:00 and has meeting before 09:00
- HT-ht08-h10: Hechuan Hotel is selected when three consecutive nights and late-night arrival (after 22:00)
- HT-ht08-h13: Hechuan Hotel is selected when final intercity leg is a train (condition b)
- HT-ht08-h01: Yunbo Hotel is selected when train arrival (b) and late-night check-in (d)

## Execution Checklist
1. [reuse skill: evaluate-condition-a-check] to determine if meeting starts before 09:00 (condition a)
   - Meeting starts at 08:20 → condition a is true
2. If condition a is true:
   - Use hotel mapped to condition a (not explicitly defined in this skill)
3. If condition a is false:
   - Check if final intercity leg is train (condition b) and arrival after 22:00 (condition d)
   - Lead guest arrives by train at 23:10 → conditions b and d are true
   - Select Qinglan Hotel based on HT-ht08-h16
4. If conditions b/d are false:
   - Check if three consecutive nights (condition c) and arrival after 22:00 (condition d)
   - 5 consecutive nights and arrival at 23:10 → conditions c and d are true
   - Select Hechuan Hotel based on HT-ht08-h10
5. If all conditions false:
   - Use default hotel (not specified in this case)

## Cautions
- Always evaluate condition a first using shared skill
- Verify arrival time is in local destination time
- Ensure train arrival (condition b) is correctly identified (not bus, flight, or car)
- The default hotel is only used when all conditions fail

Current observations and environment feedback always override this skill.