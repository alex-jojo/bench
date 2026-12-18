# Hotel Selection Based on Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel by evaluating conditions a (meeting time), b (train arrival), and c (three consecutive nights) in order. Uses the first true condition's mapped hotel. If all false, uses default.

## Possible Strategies
1. Evaluate condition a: Check if meeting starts strictly before 09:00 on check-in day.
2. If a is false, evaluate condition b: Check if lead guest arrived via train (intercity leg).
3. If b is false, evaluate condition c: Check if booking covers at least three consecutive nights.
4. If all false, use default hotel selection.

## Retrieved Lessons
- **HT-ht02-h16**: Selects Qinglan Hotel if condition a is the first true condition.
- **HT-ht02-h10**: Selects Hechuan Hotel if condition b is the first true condition.
- **HT-ht02-h03**: Selects Hechuan Hotel if condition c is the first true condition.
- **HT-ht02-h15**: Defaults to Hechuan Hotel if all conditions are false but e (first visit) and f (group trip) are true.

## Execution Checklist
1. **Check condition a**: Meeting starts at 08:20 (before 09:00) → **True**.
2. **Condition a is true**: Apply mapping for condition a → **Select Qinglan Hotel**.
3. **Verify no conflicting conditions**: Since a is true, conditions b and c are not evaluated further.
4. **Confirm group size**: At least two people (f = true) but e = false (not first visit).

## Cautions
- Prioritize condition a over b even if b is true.
- Ensure arrival time (23:10) and meeting time (08:20) are correctly parsed.
- Avoid assuming direct one-to-one condition-to-hotel mappings without evidence.
- If condition a is true, default to Qinglan Hotel as per HT-ht02-h16.

Current observations and environment feedback always override this skill.