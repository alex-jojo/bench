# Business Trip Hotel Selection

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct hotel selection based on company travel policy conditions, prioritizing evaluation of condition a (meeting time), followed by condition d (arrival time), then condition b (transport type).

## Possible Strategies
1. Evaluate condition a first using the shared `evaluate-condition-a-check` skill.
2. If condition a is true, apply hotel selection logic based on combined conditions a and b (train arrival).
3. If condition a is false, check condition d (arrival after 22:00) and condition c (three consecutive nights).
4. If condition d is true and condition c is true, select Hechuan Hotel.
5. If condition b (train arrival) is true and condition a is false, select Hechuan Hotel.
6. Default to Hechuan Hotel if all conditions fail.

## Retrieved Lessons
- HT-ht08-h16: When condition a (meeting before 09:00) and condition b (train arrival) are both true, select Qinglan Hotel.
- HT-ht08-h10: When condition c (three consecutive nights) and condition d (arrival after 22:00) are both true, select Hechuan Hotel.
- HT-ht08-h13: When condition b (train arrival) is true and condition a is false, select Hechuan Hotel.

## Execution Checklist
1. Use `evaluate-condition-a-check` to determine if meeting starts before 09:00 (condition a).
2. If condition a is true:
   - Check if final leg is train (condition b).
   - If both a and b are true, select **Qinglan Hotel**.
3. If condition a is false:
   - Check if arrival is after 22:00 (condition d) and booking covers at least three consecutive nights (condition c).
   - If both c and d are true, select **Hechuan Hotel**.
4. If condition a is false and condition b is true (train arrival), select **Hechuan Hotel**.
5. If none of the conditions apply, default to **Hechuan Hotel**.

## Cautions
- Always evaluate condition a first using the shared skill.
- Ensure train arrival (condition b) is explicitly verified using local time.
- Do not select Qinglan Hotel if condition a is false.
- Default to Hechuan Hotel if all conditions fail.

Current observations and environment feedback always override this skill.