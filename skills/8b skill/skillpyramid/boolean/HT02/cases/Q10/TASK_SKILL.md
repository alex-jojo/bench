# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a (pre-09:00 meeting), b (train arrival), and c (three-night stay) in order. Uses task-specific hotel mappings when conditions are met.

## Possible Strategies
1. Check if the first meeting is before 09:00 (condition a)
2. Verify if the lead guest arrived via train (condition b)
3. Confirm if the booking covers three consecutive nights (condition c)
4. If all conditions are false, use the default hotel selection

## Retrieved Lessons
- When condition a is true (meeting before 09:00), select Qinglan Hotel
- When condition b is true (train arrival), select Hechuan Hotel
- When condition c is true (three-night stay), select hotel for extended stays
- Default selection applies when all conditions are false

## Execution Checklist
- Check if the first meeting is strictly before 09:00 on the check-in day (08:45 → true)
- Verify the lead guest's intercity leg (flight → condition b is false)
- Confirm the booking duration (one night → condition c is false)
- Since condition a is true and evaluated first, select Qinglan Hotel

## Cautions
- Assumes condition evaluation order is a → b → c
- Arrival time on the day after check-in (00:20) affects condition d but not the primary selection criteria
- Only applies when conditions a, b, c are explicitly checked in sequence

Current observations and environment feedback always override this skill.