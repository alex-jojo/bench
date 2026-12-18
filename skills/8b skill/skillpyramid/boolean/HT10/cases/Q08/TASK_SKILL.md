# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct hotel by evaluating conditions a (early meeting), b (train arrival), and c (three consecutive nights) in sequence. If none are true, use the default logic. Prioritize conditions related to meeting timing, arrival method, and stay duration.

## Possible Strategies
1. Check if the meeting starts before 09:00 (condition a). If true, apply the associated hotel selection.
2. Verify if the intercity leg is a train (condition b). If true, apply the associated hotel selection.
3. Confirm if the stay includes three consecutive nights (condition c). If true, select Qinglan Hotel.
4. If all a, b, c are false, apply overrides for late arrival (d) and first-time visits (e).

## Retrieved Lessons
- **Condition c (three consecutive nights)** maps to **Qinglan Hotel** when it is the first true condition (ht-ht10-h07).
- **Condition d (arrival after 22:00)** and **e (first visit)** may influence selection but only if a, b, c are false (HT-ht10-h13).
- **Condition b (train arrival)** takes priority over d when both are true, but this scenario does not apply here (HT-ht10-h03).

## Execution Checklist
1. **Check condition a**: The meeting starts at 09:30, which is after 09:00 → **false**.
2. **Check condition b**: The intercity leg is a flight → **false** (b = false for flight).
3. **Check condition c**: The stay is for 3 consecutive nights → **true**.
4. **Condition c is the first true condition** → Select **Qinglan Hotel**.
5. **Verify no overrides apply**: Conditions d (arrival at 23:00) and e (first visit) are true but do not override condition c.

## Cautions
- Ensure conditions are evaluated in strict order: a → b → c.
- Condition c takes precedence even if d and e are true.
- Avoid selecting Hechuan Hotel when condition c is the first true condition.

Current observations and environment feedback always override this skill.