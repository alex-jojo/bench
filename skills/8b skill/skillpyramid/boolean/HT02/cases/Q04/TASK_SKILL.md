# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a (meeting time), b (train arrival), and c (three consecutive nights) in order. Select the first true condition's mapped hotel; use the default if all conditions are false.

## Possible Strategies
1. Check if the meeting starts strictly before 09:00 (condition a)
2. Verify if the lead guest arrives via train (condition b)
3. Confirm if the stay covers three consecutive nights (condition c)
4. If all conditions are false, use the default hotel selection

## Retrieved Lessons
- When condition a is true (meeting before 09:00), select Qinglan Hotel
- When condition b is true (train arrival) and prioritized, select Hechuan Hotel
- When condition c is true (three consecutive nights) and prioritized, select Hechuan Hotel
- For first-time group visits (e = true and f = true), default to Hechuan Hotel if all conditions are false

## Execution Checklist
- Check if the first meeting starts at 08:30 (condition a = true)
- Confirm the lead guest arrives via high-speed train (condition b = true)
- Verify the stay is for 3 consecutive nights (condition c = true)
- Since condition a is the first true condition, select Qinglan Hotel

## Cautions
- Conditions must be evaluated in strict order (a → b → c → default)
- First true condition takes precedence; no condition overrides the priority order
- Default selection only applies if all conditions (a, b, c) are false
- Ensure arrival time (23:00) and first visit (e = true) are considered but do not affect condition evaluation order

Current observations and environment feedback always override this skill.