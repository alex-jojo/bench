# Hotel Selection Based on Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate hotel based on the evaluation of conditions a (early meeting), b (train arrival), and c (three consecutive nights) in sequence, using the first true condition to determine the hotel selection.

## Possible Strategies
1. Evaluate conditions in the order: a → b → c.
2. If condition a (meeting before 09:00) is true, select Qinglan Hotel.
3. If condition b (train arrival) is true, select Yunbo Hotel.
4. If condition c (three consecutive nights) is true, select Hechuan Hotel.
5. If all conditions are false, use the default (Songting Hotel).

## Retrieved Lessons
- **Condition a (meeting before 09:00)**: The first meeting starts at 08:59, which satisfies condition a. This directly maps to Qinglan Hotel.
- **Condition b (train arrival)**: The lead guest arrives by an intercity coach, making condition b false.
- **Condition c (three consecutive nights)**: The booking covers three consecutive nights, satisfying condition c. However, since condition a is true and evaluated first, it takes precedence.
- **Default Policy**: Only applies if all conditions (a, b, c) are false.

## Execution Checklist
1. **Check condition a**: Verify the meeting starts before 09:00 (08:59 → true).
2. **Check condition b**: Confirm the intercity leg is a train (coach → false).
3. **Check condition c**: Ensure the booking covers three consecutive nights (true).
4. **Select hotel**: Since condition a is the first true condition, select **Qinglan Hotel**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c).
- Ensure the lead guest's intercity leg is correctly identified (coach → condition b is false).
- The default policy (Songting Hotel) applies only if all three conditions are false.
- Avoid relying on conditions d, e, or f as they are not part of the three ordered conditions.

Current observations and environment feedback always override this skill.