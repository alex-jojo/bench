# Hotel Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a → b → c in order and applying the first true condition or default.

## Possible Strategies
1. Check if condition a (meeting before 09:00) is true
2. If false, check condition b (train intercity arrival)
3. If false, check condition c (three consecutive nights)
4. If all false, use default selection
5. Apply the first true condition's hotel mapping rule

## Retrieved Lessons
- When condition `b` (train intercity arrival) is true and no earlier conditions (a/c) are true, select **Hechuan Hotel**
- Train arrival (b = true) takes precedence over other conditions in the evaluation order
- Three-night stays (c = true) only apply when explicitly met
- Arrival times before 22:00 (d = false) do not trigger Qinglan Hotel selection
- Trip duration of one night automatically makes condition c false

## Execution Checklist
1. Verify arrival time is 20:40 (before 22:00) → condition d is false
2. Confirm lead guest has visited before → condition e is false
3. Check party size (3 travelers) → condition f is true
4. Confirm intercity transport is high-speed train → condition b is true
5. Verify first meeting is at 14:00 → condition a is false
6. Since condition b is true and no earlier conditions are true, select **Hechuan Hotel**

## Cautions
- Ensure strict adherence to a → b → c evaluation order
- Train arrival (b = true) overrides other conditions even if stay duration is not met
- Single-night stays automatically invalidate condition c
- Default selection only applies if all conditions are false
- Verify intercity transport type before applying condition b

Current observations and environment feedback always override this skill.