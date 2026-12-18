# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel by evaluating conditions a (early meeting), b (train arrival), c (three-night stay), and default in order, mapping the first true condition to a specific hotel.

## Possible Strategies
1. Check if the lead guest arrives via train (condition b = true)
2. Verify meeting time against 09:00 threshold (condition a)
3. Confirm stay duration for three consecutive nights (condition c)
4. Use default if all conditions fail

## Retrieved Lessons
- When condition b (train arrival) is true and evaluated before other conditions, select Hechuan Hotel
- Condition a (meeting before 09:00) maps to Qinglan Hotel but is overridden by train arrival
- Single-night stays (condition c = false) do not trigger three-night hotel selection
- Arrival time comparisons use 22:00 cutoff for condition d, but this trip's arrival is at 19:30 (d = false)

## Execution Checklist
- Confirm arrival method: high-speed train (b = true)
- Verify meeting time: 09:30 (a = false)
- Check stay duration: 1 night (c = false)
- Since condition b is true and evaluated first, select Hechuan Hotel

## Cautions
- Ensure arrival time comparisons use 22:00 cutoff for condition d
- Single-night stays do not trigger condition c
- Train arrival (b = true) overrides first-time visit (e = false) and group size (f = false) considerations
- Always evaluate conditions in strict order (a → b → c → default)

Current observations and environment feedback always override this skill.