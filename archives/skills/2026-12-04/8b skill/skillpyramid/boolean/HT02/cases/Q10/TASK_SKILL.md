# Hotel Selection by Condition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate hotel based on evaluated conditions in priority order (a → b → c) and default logic for business trip itineraries.

## Possible Strategies
1. Evaluate conditions in priority order: a → b → c
2. Check if meeting starts before 09:00 on check-in day (condition a)
3. Verify intercity travel mode for lead guest (condition b)
4. Confirm booking duration (condition c)
5. Use default logic if all conditions a, b, c are false

## Retrieved Lessons
- Condition a (meeting before 09:00) selects **Hechuan Hotel**
- Condition b (train arrival) selects **Hechuan Hotel**
- Condition c (three consecutive nights) selects **Hechuan Hotel**
- Default logic prioritizes arrival time (d), first visit (e), and group size (f)

## Execution Checklist
- Check if first meeting is before 09:00 on check-in day (08:45 → **true**)
- Verify lead guest's intercity arrival method (flight → **b = false**)
- Confirm booking duration (1 night → **c = false**)
- Since condition a is true, select **Hechuan Hotel**

## Cautions
- Conditions are evaluated in strict priority order (a → b → c)
- Arrival time (d) only influences default logic
- Single-trip scenarios may trigger default selection
- Always use local destination time for calculations

Current observations and environment feedback always override this skill.