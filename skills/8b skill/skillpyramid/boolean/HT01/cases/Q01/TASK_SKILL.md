# Hotel Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select a hotel based on conditions a (early meeting), b (train arrival), c (consecutive nights), and a default. Conditions are evaluated in order: a → b → c → default.

## Possible Strategies
1. Check if condition a (meeting before 09:00) is true. If yes, select Qinglan Hotel.
2. If a is false, check condition b (train arrival). If true, select Yunbo Hotel.
3. If b is false, check condition c (three consecutive nights). If true, select Hechuan Hotel.
4. If all conditions are false, use the default (Qinglan Hotel).

## Retrieved Lessons
- Condition a (meeting before 09:00) maps to Qinglan Hotel.
- Condition b (train arrival) maps to Yunbo Hotel.
- Condition c (three consecutive nights) maps to Hechuan Hotel.
- Default selection is Qinglan Hotel.

## Execution Checklist
- **Check condition a:** Meeting starts at 08:30 (before 09:00) → True. Select Qinglan Hotel.
- **Verify condition b:** High-speed train arrival → True. (But a is true, so this is secondary.)
- **Confirm condition c:** Three consecutive nights → True. (But a is true, so this is secondary.)
- **Default:** Only used if all conditions a, b, c are false.

## Cautions
- Conditions must be evaluated in strict order: a → b → c → default.
- Ensure timing data for a and d is accurate. Arrival after 22:00 (d) affects default but not the three conditions.
- The default selection is Qinglan Hotel unless overridden by a higher-priority condition.

Current observations and environment feedback always override this skill.