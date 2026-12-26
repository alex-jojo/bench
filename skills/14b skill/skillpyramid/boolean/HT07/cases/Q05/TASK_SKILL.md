# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate company travel policy conditions to select the correct contract hotel from four options, prioritizing specific criteria and falling back to Qinglan Hotel when no conditions apply.

## Possible Strategies
1. Check if arrival time meets d = true (after 22:00)
2. Verify if intercity travel mode satisfies b = true (train)
3. Confirm if meeting starts before 09:00 (a = true)
4. Use Qinglan Hotel as default if all conditions fail

## Retrieved Lessons
- HT-ht07-h19: Hechuan Hotel is selected when train arrival (b=true), late arrival (d=true), and early meeting (a=true) all apply
- HT-ht07-h10: Hechuan Hotel is selected for 3+ night stays (c=true) with late arrivals (d=true)
- HT-ht07-h14: Hechuan Hotel is selected for train travel (b=true) with group travel (f=true)

## Execution Checklist
1. Evaluate condition a: Is the first meeting the morning after check-in strictly before 09:00? (False in this case - meeting at 14:00)
2. Evaluate condition b: Is the final intercity leg a train? (False - flight used)
3. Evaluate condition c: Does the booking cover at least three consecutive nights? (False - one night stay)
4. If all three conditions are false, select Qinglan Hotel as default

## Cautions
- Arrival time comparisons must use local destination time
- Intercity travel mode classification (train vs flight/car) is critical
- Meeting time threshold is strictly before 09:00
- Default Qinglan Hotel selection only applies when all three conditions (a, b, c) are false

Current observations and environment feedback always override this skill.