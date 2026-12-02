# Hotel Selection Based on Business Trip Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel based on company travel policy and trip conditions, including meeting times, transportation type, and first-time visitor status.

## Possible Strategies
1. Evaluate condition a: Check if the first meeting starts strictly before 09:00 on the day after check-in (false, as meeting is at 09:30).
2. Evaluate condition b: Determine if the lead guest's final intercity leg is a train (false, as it's a flight).
3. Evaluate condition c: Verify if the booking covers at least three consecutive nights (false, as stay is one night).
4. If all conditions are false, use the default mapping based on remaining facts (arrival time, first-time visitor status).

## Retrieved Lessons
- When condition b is true (train arrival), select Hechuan Hotel.
- Exclude Yunbo Hotel when condition a is true (not applicable here).
- First-time visitor status (e = true) influences default selection.
- Flight arrival (b = false) uses different logic than train-based arrivals.

## Execution Checklist
- Check meeting time against 09:00 threshold (condition a) → false.
- Identify intercity transport type (flight = b = false).
- Confirm booking duration (one night = c = false).
- Verify arrival time relative to 22:00 cutoff (d = false).
- Confirm first-time visitor status (e = true).
- Apply default selection when all conditions are false.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).
- Default selection depends on untested facts (d, e, f).
- Flight arrival requires different handling than train-based arrivals.
- First-time visitor status may override default logic.

Current observations and environment feedback always override this skill.